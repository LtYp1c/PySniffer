import sys
from PySide6.QtWidgets import QApplication
from views.welcomeWindow import Ui_slctIfaceForm
from views.mainWindow import Ui_MainWindow
from models.select_interface import get_interfaces
from models.capture_packets import capture_packets
import threading

class AppController:
    def __init__(self):
        self.app = QApplication.instance()
        if self.app is None:
            self.app = QApplication(sys.argv)
        # 初始化视图
        self.welcome_window = None
        self.main_window = None
        self.welcome_ui = None
        self.main_ui = None
        # 获取网卡列表
        self.interfaces = get_interfaces()
        # print(self.interfaces)
        # 抓包控制
        self.stop_capture_event = threading.Event()
        self.capture_thread = None
        self.packets = []
    
    def start_welcome_window(self):
        from PySide6.QtWidgets import QWidget
        self.welcome_window = QWidget()
        self.welcome_ui = Ui_slctIfaceForm()  # 保存UI实例的引用
        self.welcome_ui.setupUi(self.welcome_window)
        self.welcome_ui.show_ifaces_list(self.interfaces)
        self.setup_welcome_connections()  # 设置欢迎窗口的信号连接
        self.welcome_window.show()
        return self.welcome_window
    
    def start_main_window(self):
        from PySide6.QtWidgets import QMainWindow
        self.main_window = QMainWindow()
        self.main_ui = Ui_MainWindow()
        self.main_ui.setupUi(self.main_window)
        self.main_window.show()

        print(f"mainwindow捕获过滤器：{self.captureFilter}")
        # 展示网卡列表下拉选框
        self.main_ui.show_ifaces_list(self.interfaces)
        self.main_ui.ifaceComboBox.setCurrentText(self.selected_iface)
        self.setup_main_connections()   # 设置主界面的信号与槽

        # 开始抓包
        self.start_capture_thread()
        self.main_ui.ifaceComboBox.setEnabled(False)
        self.main_ui.startPushButton.setEnabled(False)

        return self.main_window

    def setup_welcome_connections(self):
        """
        welcomeWindow的信号连接
        """
        # 连接treeWidget的item双击信号
        self.welcome_ui.treeWidget.itemDoubleClicked.connect(self.on_iface_item_double_clicked)
    
    def on_iface_item_double_clicked(self, item, column):
        """
        welcomeWindow的选择网卡的双击事件
        """
        print(f"welcomewindow双击了 {item.text(0)}")

        self.selected_iface = item.text(0)
        self.captureFilter = self.welcome_ui.CaptureFilterLine.text()
        self.welcome_window.close()
        self.start_main_window()

    def setup_main_connections(self):
        """
        mainWindow的信号连接
        """
        self.main_ui.startPushButton.clicked.connect(self.start_capture_thread)
        self.main_ui.stopPushButton.clicked.connect(self.stop_capture)
        self.main_ui.resetPushButton.clicked.connect(self.reset_packets_list)
        self.main_ui.ifaceComboBox.currentTextChanged.connect(self.change_interface)
    
    def change_interface(self):
        self.selected_iface = self.main_ui.ifaceComboBox.currentText()
        print(f"changeinterface当前选择的网卡为：{self.selected_iface}")

    def start_capture_thread(self):
        """
        启动抓包线程
        """
        self.main_ui.startPushButton.setEnabled(False)
        self.main_ui.stopPushButton.setEnabled(True)
        self.main_ui.ifaceComboBox.setEnabled(False)
        self.stop_capture_event.clear()
        self.capture_thread = threading.Thread(
            target=self.capture_packets_in_thread,
            daemon=True,     # 设置为守护线程
            name="capture_thread"
        )
        self.capture_thread.start()
        print(f"抓包线程启动了{self.capture_thread.name}")

    def test(self):
        print("点击了一次按钮")
    
    def stop_capture(self):
        """
        停止抓包
        """
        self.stop_capture_thread()
        self.main_ui.startPushButton.setEnabled(True)
        self.main_ui.ifaceComboBox.setEnabled(True)
        self.main_ui.stopPushButton.setEnabled(False)
    
    def stop_capture_thread(self):
        """
        停止抓包线程
        """
        if self.capture_thread and self.capture_thread.is_alive():
            print("发送停止抓包线程信号...")
            self.stop_capture_event.set()
            self.capture_thread.join(timeout=5)  # 等待线程结束，最多等待2秒
            if self.capture_thread.is_alive():
                print("抓包线程未能及时停止")
            else:
                print("抓包线程已停止")

    def capture_packets_in_thread(self):
        """
        启动抓包
        """
        self.packets = capture_packets(self.selected_iface, self.captureFilter, self.stop_capture_event)

    def reset_packets_list(self):
        self.packets = []

    def run(self):
        """
        运行应用
        """
        self.start_welcome_window()
        
        return self.app.exec()