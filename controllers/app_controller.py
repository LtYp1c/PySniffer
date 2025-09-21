import sys
import time
from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QMessageBox
from PySide6.QtCore import QTimer
from views.welcomeWindow import Ui_slctIfaceForm
from views.mainWindow import Ui_MainWindow
from models.select_interface import get_interfaces
from controllers.thread_manager import PacketCaptureThreadManager
from models.helper import get_packet_protocol_info
import queue

class AppController:
    def __init__(self):
        self.app = QApplication(sys.argv)
        # 初始化视图
        self.welcome_window = None
        self.main_window = None
        self.welcome_ui = None
        self.main_ui = None        
        self.total_captured_count = 0  # 总捕获数据包计数

        # 获取网卡列表
        self.interfaces = get_interfaces()

        self.thread_manager = PacketCaptureThreadManager()

        # 使用队列在线程间传递数据包
        self.packet_queue = queue.Queue(maxsize=10000)  # 限制队列大小
        self.pending_packets = []  # 待处理的数据包缓冲区
        
        # 存储所有捕获的数据包对象，用于详细分析
        self.captured_packets = []  # 添加这一行来存储数据包对象
        
        # 定时更新UI
        self.ui_update_timer = QTimer()
        self.ui_update_timer.timeout.connect(self.update_ui_with_pending_packets)
        self.ui_update_timer.setInterval(100)  # 每100ms更新一次UI
        
        # 队列处理定时器：从队列中取出数据包到缓冲区
        self.queue_process_timer = QTimer()
        self.queue_process_timer.timeout.connect(self.process_packet_queue)
        self.queue_process_timer.setInterval(50)  # 每50ms处理一次队列
    
    def start_welcome_window(self):
        self.welcome_window = QWidget()
        self.welcome_ui = Ui_slctIfaceForm()
        self.welcome_ui.setupUi(self.welcome_window)
        self.welcome_window.show()

        self.welcome_ui.show_ifaces_list(self.interfaces)
        # 设置当前捕获过滤器
        if hasattr(self, 'captureFilter'):
            self.welcome_ui.CaptureFilterLine.setText(self.captureFilter)
        self.setup_welcome_connections()  # 设置欢迎窗口的信号连接
        return self.welcome_window
    
    def start_main_window(self):
        self.main_window = QMainWindow()
        self.main_ui = Ui_MainWindow()
        self.main_ui.setupUi(self.main_window)
        
        # 展示网卡列表下拉选框
        self.main_ui.show_ifaces_list(self.interfaces)
        self.main_ui.ifaceComboBox.setCurrentText(self.selected_iface)
        self.setup_main_connections()   # 设置主界面的信号与槽

        self.main_window.show()

        # 首次启动自动开始抓包
        self.start_capture()
        self.main_ui.ifaceComboBox.setEnabled(False)
        self.main_ui.startPushButton.setEnabled(False)

        return self.main_window

    def on_main_window_closed(self, event):
        """
        主窗口关闭事件处理
        """
        """
        !已停用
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
    
    def on_iface_item_double_clicked(self, item, column):
        """
        welcomeWindow的选择网卡的双击事件
        """
        self.selected_iface = item.text(0)
        self.captureFilter = self.welcome_ui.CaptureFilterLine.text().strip()   # 捕获过滤器
        self.welcome_window.close()
        self.start_main_window()

    def setup_main_connections(self):
        """
        mainWindow的信号连接
        """
        self.main_ui.startPushButton.clicked.connect(self.start_capture)
        self.main_ui.stopPushButton.clicked.connect(self.stop_capture)
        self.main_ui.resetPushButton.clicked.connect(self.reset_packets_list)
        self.main_ui.ifaceComboBox.currentTextChanged.connect(self.change_interface)
        self.main_ui.packetListTreeWidget.itemClicked.connect(self.on_packet_item_clicked)
        # 添加显示过滤器按钮连接
        self.main_ui.yesPushButton.clicked.connect(self.apply_display_filter)
        # 添加菜单栏连接
        self.main_ui.actionOpen.triggered.connect(self.open_pcap_file)
        self.main_ui.actionSave.triggered.connect(self.save_captured_packets)
        self.main_ui.actionChangeCaptureFilter.triggered.connect(self.change_capture_filter)
    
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
        
        # 在analyseTreeWidget上显示数据包分层结构
        self.main_ui.display_packet_structure(packet)
        
        # 分析数据包
        try:
            # 获取协议详细信息
            protocol_info = get_packet_protocol_info(packet)
            
            info_text = f"数据包编号: {item_index + 1}\n"
            info_text += f"时间: {getattr(packet, 'time', 'N/A')}\n"
            info_text += f"总长度: {len(packet)} 字节\n"
            info_text += f"摘要: {packet.summary()}\n"
            info_text += "\n" + "="*30 + "\n"
            info_text += "协议详细信息:\n"
            info_text += "="*30 + "\n\n"
            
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

    def start_capture(self):
        """
        启动抓包
        """
        self.pending_packets.clear()
        self.ui_update_timer.start()    # 启动UI更新定时器
        self.queue_process_timer.start()

        # 启动线程
        self.thread_manager.start_capture_thread(
            interface=self.selected_iface,
            capture_filter=self.captureFilter,
            packet_queue=self.packet_queue
        )
        
        self.main_ui.startPushButton.setEnabled(False)
        self.main_ui.stopPushButton.setEnabled(True)
        self.main_ui.ifaceComboBox.setEnabled(False)
        
        # 取消停止事件
        if hasattr(self.thread_manager, '_stop_event') and self.thread_manager._stop_event:
            self.thread_manager._stop_event.clear()
        
        print("startcapture开始抓包")
        # 更新状态栏显示
        self.update_status_bar()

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
            if len(self.pending_packets) > 5000:
                print("待处理缓冲区过大，已移除")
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
            
            # 更新状态栏显示数据包数量
            self.update_status_bar()

    def stop_capture(self):
        """
        停止抓包
        """
        # 停止定时器
        if self.ui_update_timer.isActive():
            print("ui_update_timer:stop")
            self.ui_update_timer.stop()
        if self.queue_process_timer.isActive():
            print("queue_process_timer:stop")
            self.queue_process_timer.stop()
            
        self.thread_manager.stop_capture_thread()
        
        # 更新UI控件状态
        if self.main_ui:
            self.main_ui.startPushButton.setEnabled(True)
            self.main_ui.ifaceComboBox.setEnabled(True)
            self.main_ui.stopPushButton.setEnabled(False)
            
        print("抓包已停止")
        # 更新状态栏显示
        self.update_status_bar()

    def reset_packets_list(self):
        self.pending_packets.clear()
        self.captured_packets.clear()
        self.total_captured_count = 0
        # 清空队列
        while not self.packet_queue.empty():
            try:
                self.packet_queue.get_nowait()
            except queue.Empty:
                break
        if self.main_ui:
            self.main_ui.clear_packets_list()
        # 更新状态栏显示
        self.update_status_bar()

    def apply_display_filter(self):
        """
        应用显示过滤器
        """
        filter_text = self.main_ui.filterLineEdit.text()
        self.main_ui.apply_display_filter(filter_text)
        # 更新状态栏显示
        self.update_status_bar()

    def open_pcap_file(self):
        """
        打开并加载pcap文件
        """
        # 停止当前抓包（如果正在抓包）
        if (hasattr(self.thread_manager, '_thread') and 
            self.thread_manager._thread and 
            self.thread_manager._thread.isRunning()):
            self.stop_capture()
            
        # 调用UI的加载方法
        packets = self.main_ui.load_packets_from_pcap(self.main_window)
        
        if packets is None:
            # 用户取消操作或加载失败
            return
        elif packets == []:
            # 文件为空
            QMessageBox.information(self.main_window, "提示", "该pcap文件不包含任何数据包")
            return
        else:
            # 成功加载数据包
            self.reset_packets_list()
            
            # 添加加载的数据包
            self.captured_packets = packets
            self.total_captured_count = len(packets)
            
            # 更新UI
            self.main_ui.add_packets_to_list(packets)
            
            # 更新状态栏
            self.update_status_bar()
            
            QMessageBox.information(self.main_window, "成功", f"成功加载 {len(packets)} 个数据包")

    def save_captured_packets(self):
        """
        保存捕获的数据包到pcap文件
        """
        if not self.captured_packets:
            # 如果没有捕获到数据包，显示提示信息
            QMessageBox.information(self.main_window, "提示", "没有数据包可保存")
            return
            
        # 调用UI的保存方法
        success = self.main_ui.save_packets_to_pcap(self.captured_packets, self.main_window)
        
        if success:
            QMessageBox.information(self.main_window, "成功", "数据包已成功保存")
        else:
            QMessageBox.warning(self.main_window, "失败", "保存数据包失败")

    def change_capture_filter(self):
        """
        更改捕获过滤器
        """
        # 停止当前抓包
        self.stop_capture()
        
        # 关闭主窗口
        if self.main_window:
            self.main_window.close()
            self.main_window = None
            
        # 打开欢迎窗口
        self.start_welcome_window()

    def update_status_bar(self):
        """
        更新状态栏显示
        """
        if self.main_window and self.main_ui:
            # 显示UI列表中的数据包数量（可见数量）
            visible_count = self.main_ui.packetListTreeWidget.topLevelItemCount()
            # 显示总捕获数量
            total_count = self.total_captured_count
            self.main_window.statusBar().showMessage(f"列表中数据包数量: {visible_count}  总捕获数量: {total_count}")

    def run(self):
        """
        运行应用
        """
        self.start_welcome_window()
        
        return self.app.exec()