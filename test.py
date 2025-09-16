import sys
import threading
from collections import deque
from PySide6.QtWidgets import (QApplication, QMainWindow, QTreeWidget, 
                               QTreeWidgetItem, QVBoxLayout, QHBoxLayout,
                               QWidget, QSplitter, QTextEdit, QPushButton,
                               QComboBox, QLabel)
from PySide6.QtCore import Qt, QTimer, Signal, QObject
from scapy.all import sniff, Ether, IP, TCP, UDP, ARP
from scapy.layers.inet6 import IPv6

class PacketHandler(QObject):
    # 定义信号用于线程间通信
    new_packet = Signal(object)  # 发送抓取到的数据包
    update_status = Signal(str)  # 发送状态更新
    
    def __init__(self):
        super().__init__()
        self.is_sniffing = False
        self.packet_queue = deque(maxlen=1000)  # 限制队列大小防止内存溢出
        self.interface = None
        
    def start_sniffing(self, interface):
        self.interface = interface
        self.is_sniffing = True
        self.sniff_thread = threading.Thread(target=self._sniff_packets)
        self.sniff_thread.daemon = True
        self.sniff_thread.start()
        
    def stop_sniffing(self):
        self.is_sniffing = False
        
    def _sniff_packets(self):
        """抓包线程函数"""
        self.update_status.emit(f"开始在 {self.interface} 上抓包...")
        
        def packet_callback(packet):
            if self.is_sniffing:
                self.packet_queue.append(packet)
                self.new_packet.emit(packet)
        
        try:
            sniff(iface=self.interface, prn=packet_callback, store=False)
        except Exception as e:
            self.update_status.emit(f"抓包错误: {str(e)}")
            
    def get_packet_info(self, packet):
        """提取数据包基本信息"""
        packet_info = {
            'no': len(self.packet_queue),
            'time': packet.time,
            'source': '',
            'destination': '',
            'protocol': '',
            'length': len(packet),
            'info': ''
        }
        
        # 解析各层协议
        if packet.haslayer(Ether):
            packet_info['source'] = packet[Ether].src
            packet_info['destination'] = packet[Ether].dst
            
        if packet.haslayer(IP):
            packet_info['source'] = packet[IP].src
            packet_info['destination'] = packet[IP].dst
            packet_info['protocol'] = "IP"
        elif packet.haslayer(IPv6):
            packet_info['source'] = packet[IPv6].src
            packet_info['destination'] = packet[IPv6].dst
            packet_info['protocol'] = "IPv6"
        elif packet.haslayer(ARP):
            packet_info['source'] = packet[ARP].psrc
            packet_info['destination'] = packet[ARP].pdst
            packet_info['protocol'] = "ARP"
            
        if packet.haslayer(TCP):
            packet_info['protocol'] = "TCP"
            packet_info['info'] = f"Src Port: {packet[TCP].sport} -> Dst Port: {packet[TCP].dport}"
        elif packet.haslayer(UDP):
            packet_info['protocol'] = "UDP"
            packet_info['info'] = f"Src Port: {packet[UDP].sport} -> Dst Port: {packet[UDP].dport}"
            
        return packet_info
    
class PacketSnifferGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python 数据包嗅探器")
        self.setGeometry(100, 100, 1200, 800)
        
        # 初始化抓包处理器
        self.packet_handler = PacketHandler()
        
        # 设置UI
        self.setup_ui()
        
        # 连接信号和槽
        self.packet_handler.new_packet.connect(self.add_packet_to_list)
        self.packet_handler.update_status.connect(self.update_status_bar)
        
        # 获取可用网络接口
        self.interfaces = self.get_available_interfaces()
        self.interface_combo.addItems(self.interfaces)
        
        # 存储数据包
        self.packets = []
        
    def setup_ui(self):
        # 主布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # 控制面板
        control_layout = QHBoxLayout()
        self.interface_combo = QComboBox()
        self.start_button = QPushButton("开始抓包")
        self.stop_button = QPushButton("停止抓包")
        self.stop_button.setEnabled(False)
        self.clear_button = QPushButton("清空列表")
        
        control_layout.addWidget(QLabel("选择接口:"))
        control_layout.addWidget(self.interface_combo)
        control_layout.addWidget(self.start_button)
        control_layout.addWidget(self.stop_button)
        control_layout.addWidget(self.clear_button)
        control_layout.addStretch()
        
        # 数据包列表
        self.packet_list = QTreeWidget()
        self.packet_list.setHeaderLabels(["No.", "Time", "Source", "Destination", "Protocol", "Length", "Info"])
        self.packet_list.header().setStretchLastSection(False)
        self.packet_list.setAlternatingRowColors(True)
        
        # 数据包详情显示
        self.packet_detail = QTextEdit()
        self.packet_detail.setReadOnly(True)
        
        # 分割窗口
        splitter = QSplitter(Qt.Vertical)
        splitter.addWidget(self.packet_list)
        splitter.addWidget(self.packet_detail)
        splitter.setSizes([400, 200])
        
        # 状态栏
        self.status_bar = QLabel()
        self.status_bar.setText("就绪")
        
        # 添加到主布局
        main_layout.addLayout(control_layout)
        main_layout.addWidget(splitter)
        main_layout.addWidget(self.status_bar)
        
        # 连接按钮信号
        self.start_button.clicked.connect(self.start_sniffing)
        self.stop_button.clicked.connect(self.stop_sniffing)
        self.clear_button.clicked.connect(self.clear_packet_list)
        self.packet_list.itemClicked.connect(self.show_packet_detail)
        
    def get_available_interfaces(self):
        # 这里应该实现获取系统可用网络接口的逻辑
        # 简化示例，返回一些常见接口
        return ["eth0", "WLAN", "lo", "any"]
    
    def start_sniffing(self):
        interface = self.interface_combo.currentText()
        if interface:
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.packet_handler.start_sniffing(interface)
    
    def stop_sniffing(self):
        self.packet_handler.stop_sniffing()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.update_status_bar("抓包已停止")
    
    def clear_packet_list(self):
        self.packet_list.clear()
        self.packets.clear()
        self.packet_detail.clear()
    
    def add_packet_to_list(self, packet):
        # 获取数据包信息
        packet_info = self.packet_handler.get_packet_info(packet)
        
        # 保存原始数据包
        self.packets.append(packet)
        
        # 创建列表项
        item = QTreeWidgetItem(self.packet_list)
        item.setText(0, str(packet_info['no']))
        item.setText(1, f"{packet_info['time']:.6f}")
        item.setText(2, packet_info['source'])
        item.setText(3, packet_info['destination'])
        item.setText(4, packet_info['protocol'])
        item.setText(5, str(packet_info['length']))
        item.setText(6, packet_info['info'])
        
        # 自动滚动到最后
        self.packet_list.scrollToItem(item)
    
    def show_packet_detail(self, item, column):
        # 获取选中数据包的索引
        index = self.packet_list.indexOfTopLevelItem(item)
        if 0 <= index < len(self.packets):
            packet = self.packets[index]
            detail_text = self.analyze_packet(packet)
            self.packet_detail.setPlainText(detail_text)
    
    def analyze_packet(self, packet):
        """分析数据包并返回详细信息"""
        result = []
        
        # 以太网层
        if packet.haslayer(Ether):
            result.append("=== 以太网层 ===")
            result.append(f"源MAC: {packet[Ether].src}")
            result.append(f"目标MAC: {packet[Ether].dst}")
            result.append(f"类型: 0x{packet[Ether].type:04x}")
            result.append("")
        
        # IP层
        if packet.haslayer(IP):
            result.append("=== IP层 ===")
            result.append(f"版本: {packet[IP].version}")
            result.append(f"头部长度: {packet[IP].ihl * 4} 字节")
            result.append(f"服务类型: {packet[IP].tos}")
            result.append(f"总长度: {packet[IP].len}")
            result.append(f"标识: {packet[IP].id}")
            result.append(f"分段偏移: {packet[IP].frag}")
            result.append(f"生存时间: {packet[IP].ttl}")
            result.append(f"协议: {packet[IP].proto}")
            result.append(f"头部校验和: 0x{packet[IP].chksum:04x}")
            result.append(f"源IP: {packet[IP].src}")
            result.append(f"目标IP: {packet[IP].dst}")
            result.append("")
        
        # TCP层
        if packet.haslayer(TCP):
            result.append("=== TCP层 ===")
            result.append(f"源端口: {packet[TCP].sport}")
            result.append(f"目标端口: {packet[TCP].dport}")
            result.append(f"序列号: {packet[TCP].seq}")
            result.append(f"确认号: {packet[TCP].ack}")
            result.append(f"数据偏移: {packet[TCP].dataofs}")
            result.append(f"保留: {packet[TCP].reserved}")
            result.append(f"标志: {packet[TCP].flags}")
            result.append(f"窗口大小: {packet[TCP].window}")
            result.append(f"校验和: 0x{packet[TCP].chksum:04x}")
            result.append(f"紧急指针: {packet[TCP].urgptr}")
            result.append("")
            
            # 如果有数据负载
            if packet[TCP].payload:
                result.append("=== 数据负载 ===")
                result.append(f"负载长度: {len(packet[TCP].payload)} 字节")
                try:
                    # 尝试解码为文本
                    payload_str = str(packet[TCP].payload, 'utf-8', errors='ignore')
                    if len(payload_str) > 200:
                        payload_str = payload_str[:200] + "..."
                    result.append(f"内容: {payload_str}")
                except:
                    result.append("内容: [二进制数据]")
                result.append("")
        
        # UDP层
        elif packet.haslayer(UDP):
            result.append("=== UDP层 ===")
            result.append(f"源端口: {packet[UDP].sport}")
            result.append(f"目标端口: {packet[UDP].dport}")
            result.append(f"长度: {packet[UDP].len}")
            result.append(f"校验和: 0x{packet[UDP].chksum:04x}")
            result.append("")
        
        # 原始十六进制转储
        result.append("=== 原始数据 ===")
        hexdump = self.hex_dump(bytes(packet))
        result.append(hexdump)
        
        return "\n".join(result)
    
    def hex_dump(self, data, width=16):
        """生成十六进制转储"""
        result = []
        for i in range(0, len(data), width):
            # 十六进制部分
            hex_part = ' '.join(f'{b:02x}' for b in data[i:i+width])
            # ASCII部分
            ascii_part = ''.join(chr(b) if 32 <= b < 127 else '.' for b in data[i:i+width])
            # 行号
            result.append(f'{i:04x}  {hex_part:<48}  {ascii_part}')
        return '\n'.join(result)
    
    def update_status_bar(self, message):
        self.status_bar.setText(message)

def main():
    app = QApplication(sys.argv)
    window = PacketSnifferGUI()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()