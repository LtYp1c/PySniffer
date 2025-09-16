import sys
import time
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from views.welcomeWindow import Ui_slctIfaceForm
from views.mainWindow import Ui_MainWindow
from models.select_interface import get_interfaces
from controllers.thread_manager import PacketCaptureThreadManager
from models.helper import get_packet_protocol_info, format_packet_structure, analyze_packet_details
import threading
import queue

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
        # 抓包线程管理器
        self.thread_manager = PacketCaptureThreadManager()
        
        self.total_captured_count = 0  # 总捕获数据包计数

        # 使用队列在线程间安全传递数据包
        self.packet_queue = queue.Queue(maxsize=1000)  # 限制队列大小
        self.pending_packets = []  # 待处理的数据包缓冲区
        
        # 存储所有捕获的数据包对象，用于详细分析
        self.captured_packets = []  # 添加这一行来存储数据包对象
        
        # 定时更新UI相关
        self.ui_update_timer = QTimer()
        self.ui_update_timer.timeout.connect(self.update_ui_with_pending_packets)
        self.ui_update_timer.setInterval(100)  # 每100ms更新一次UI
        
        # 队列处理定时器：从队列中取出数据包到缓冲区
        self.queue_process_timer = QTimer()
        self.queue_process_timer.timeout.connect(self.process_packet_queue)
        self.queue_process_timer.setInterval(50)  # 每50ms处理一次队列
        
        # 停止事件
        self.stop_capture_event = threading.Event()
    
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
        
        # 连接窗口关闭事件
        self.main_window.closeEvent = self.on_main_window_closed
        
        print(f"mainwindow捕获过滤器：{self.captureFilter}")
        # 展示网卡列表下拉选框
        self.main_ui.show_ifaces_list(self.interfaces)
        self.main_ui.ifaceComboBox.setCurrentText(self.selected_iface)
        self.setup_main_connections()   # 设置主界面的信号与槽

        self.main_window.show()

        # 开始抓包
        self.start_capture_thread()
        self.main_ui.ifaceComboBox.setEnabled(False)
        self.main_ui.startPushButton.setEnabled(False)

        return self.main_window

    def on_main_window_closed(self, event):
        """
        主窗口关闭事件处理
        """
        print("主窗口正在关闭...")
        # 停止抓包
        self.stop_capture()
        # 停止所有定时器
        if self.ui_update_timer.isActive():
            self.ui_update_timer.stop()
        if self.queue_process_timer.isActive():
            self.queue_process_timer.stop()
        # 接受关闭事件
        event.accept()
    
    def setup_welcome_connections(self):
        """
        welcomeWindow的信号连接
        """
        # 连接treeWidget的item双击信号
        self.welcome_ui.treeWidget.itemDoubleClicked.connect(self.on_iface_item_double_clicked)
        
        # 确保只连接一次信号
        self.welcome_ui.treeWidget.itemDoubleClicked.connect(self.on_iface_item_double_clicked)
    
    def on_iface_item_double_clicked(self, item, column):
        """
        welcomeWindow的选择网卡的双击事件
        """
        print(f"welcomewindow双击了 {item.text(0)}")

        self.selected_iface = item.text(0)
        self.captureFilter = self.welcome_ui.CaptureFilterLine.text().strip()  # 去除首尾空格
        # 断开信号连接，避免重复触发
        self.welcome_ui.treeWidget.itemDoubleClicked.disconnect(self.on_iface_item_double_clicked)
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
        # 连接数据包列表项点击事件
        self.main_ui.packetListTreeWidget.itemClicked.connect(self.on_packet_item_clicked)
    
    def on_packet_item_clicked(self, item, column):
        """
        当用户点击数据包列表中的项目时，显示数据包的详细分析
        """
        # 获取项目索引
        item_index = self.main_ui.packetListTreeWidget.indexOfTopLevelItem(item)
        
        # 检查索引是否有效
        if item_index < 0 or item_index >= len(self.captured_packets):
            self.main_ui.RawPlainTextEdit.setPlainText("无法找到对应的数据包")
            return
            
        # 获取对应的数据包对象
        packet = self.captured_packets[item_index]
        
        # 分析数据包
        try:
            # 获取协议详细信息
            protocol_info = get_packet_protocol_info(packet)
            
            # 构建显示文本
            info_text = f"数据包编号: {item_index + 1}\n"
            info_text += f"时间: {getattr(packet, 'time', 'N/A')}\n"
            info_text += f"总长度: {len(packet)} 字节\n"
            info_text += f"摘要: {packet.summary()}\n"
            info_text += "\n" + "="*60 + "\n"
            info_text += "协议详细信息:\n"
            info_text += "="*60 + "\n\n"
            
            # 显示各层协议信息
            for protocol_name, fields in protocol_info.items():
                info_text += f"{protocol_name} 协议:\n"
                info_text += "-" * (len(protocol_name) + 4) + "\n"
                if protocol_name == 'Raw Data' and '十六进制转储' in fields:
                    # 特殊处理原始数据
                    info_text += f"  长度: {fields.get('长度', 'N/A')} 字节\n"
                    info_text += "  数据内容 (十六进制转储):\n"
                    info_text += fields['十六进制转储']
                else:
                    # 显示其他协议字段
                    for field_name, field_value in fields.items():
                        info_text += f"  {field_name}: {field_value}\n"
                info_text += "\n"
            
            # 添加分层结构信息
            try:
                structure_analysis = analyze_packet_details(packet)
                info_text += "\n" + "="*60 + "\n"
                info_text += "数据包分层结构:\n"
                info_text += "="*60 + "\n"
                info_text += format_packet_structure(structure_analysis)
            except Exception as e:
                info_text += f"\n无法分析数据包分层结构: {str(e)}\n"
            
            # 在RawPlainTextEdit中显示信息
            self.main_ui.RawPlainTextEdit.setPlainText(info_text)
            
        except Exception as e:
            error_text = f"分析数据包时出错:\n{str(e)}\n\n"
            error_text += f"数据包摘要: {packet.summary()}"
            self.main_ui.RawPlainTextEdit.setPlainText(error_text)

    def change_interface(self):
        """
        mainWindow的网卡切换
        """
        self.selected_iface = self.main_ui.ifaceComboBox.currentText()
        print(f"changeinterface当前选择的网卡为：{self.selected_iface}")

    def start_capture_thread(self):
        """
        启动抓包线程
        """
        # 如果已经有抓包线程在运行，先停止它
        if self.thread_manager.is_running():
            self.stop_capture()
            # 等待一段时间确保线程完全停止
            time.sleep(0.1)
        
        # 启动线程
        self.thread_manager.start_capture_thread(
            interface=self.selected_iface,
            capture_filter=self.captureFilter,
            packet_queue=self.packet_queue,
            on_thread_finished=self.on_capture_thread_finished
        )
        
        self.main_ui.startPushButton.setEnabled(False)
        self.main_ui.stopPushButton.setEnabled(True)
        self.main_ui.ifaceComboBox.setEnabled(False)
        
        # 重新创建停止事件
        if hasattr(self.thread_manager, '_stop_event') and self.thread_manager._stop_event:
            self.thread_manager._stop_event.clear()
        
        # 启动UI更新定时器
        self.pending_packets.clear()
        self.ui_update_timer.start()
        self.queue_process_timer.start()
        
        print("抓包线程已启动")

    def process_packet_queue(self):
        """
        处理数据包队列，将数据包从队列移到缓冲区
        """
        processed_packets = []
        try:
            # 从队列中获取数据包，最多处理50个以避免阻塞UI
            for _ in range(min(50, self.packet_queue.qsize())):
                try:
                    packet = self.packet_queue.get_nowait()
                    processed_packets.append(packet)
                    # 注意：这里不要调用task_done()，因为我们没有使用task_done()机制
                except queue.Empty:
                    break
        except ValueError:
            # 队列为空或其他异常
            pass
        
        if processed_packets:
            # 将数据包添加到待处理缓冲区
            self.pending_packets.extend(processed_packets)
            # 更新总捕获计数
            self.total_captured_count += len(processed_packets)
            
            # 如果待处理缓冲区过大，移除旧数据包
            if len(self.pending_packets) > 5000:  # 限制缓冲区大小
                removed_count = len(self.pending_packets) - 5000
                self.pending_packets = self.pending_packets[-5000:]
                self.total_captured_count -= removed_count  # 修正总捕获计数

    def update_ui_with_pending_packets(self):
        """
        定期将缓冲的数据包更新到UI
        """
        if not self.pending_packets:
            return
            
        # 获取待处理的数据包
        packets_to_process = self.pending_packets[:50]  # 每次最多处理50个
        self.pending_packets = self.pending_packets[50:]  # 剩余的留到下次处理
        
        if packets_to_process:
            # 存储数据包对象用于后续分析
            self.captured_packets.extend(packets_to_process)
            
            # 在主线程中更新UI
            self.main_ui.add_packets_to_list(packets_to_process)
            
            # 更新状态栏显示数据包数量（显示实际捕获的总数量）
            if self.main_window and self.main_ui:
                self.main_window.statusBar().showMessage(f"已捕获 {self.total_captured_count} 个数据包")

    def stop_capture(self):
        """
        停止抓包
        """
        # 停止定时器
        if self.ui_update_timer.isActive():
            self.ui_update_timer.stop()
        if self.queue_process_timer.isActive():
            self.queue_process_timer.stop()
            
        # 设置停止事件，通知线程准备停止
        if self.thread_manager.is_running():
            self.thread_manager.stop_capture_thread()
        
        # 处理剩余的待处理数据包
        self.update_ui_with_pending_packets()
        
        # 等待线程实际停止
        if self.thread_manager.is_running():
            self.thread_manager.wait_for_thread()
        
        # 更新UI控件状态
        if self.main_ui:
            self.main_ui.startPushButton.setEnabled(True)
            self.main_ui.ifaceComboBox.setEnabled(True)
            self.main_ui.stopPushButton.setEnabled(False)
            
        print("抓包已停止")

    def stop_capture_thread(self):
        """
        停止抓包线程
        """
        if self.thread_manager.is_running():
            self.thread_manager.stop_current_capture()
            print("抓包线程停止请求已发送")
        return True

    def on_capture_thread_finished(self):
        """
        当抓包线程结束时的处理函数
        """
        print("抓包线程已结束")

    def reset_packets_list(self):
        self.pending_packets.clear()
        self.captured_packets.clear()  # 清空存储的数据包对象
        self.total_captured_count = 0
        # 清空队列
        while not self.packet_queue.empty():
            try:
                self.packet_queue.get_nowait()
            except queue.Empty:
                break
        if self.main_ui:
            self.main_ui.clear_packets_list()
        if self.main_window and self.main_ui:
            self.main_window.statusBar().showMessage("已清空数据包列表")

    def run(self):
        """
        运行应用
        """
        self.start_welcome_window()
        
        return self.app.exec()