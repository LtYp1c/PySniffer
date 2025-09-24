# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform, QAction)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget, QMenuBar, QMenu, QFileDialog)
import time
import scapy.all as scapy

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1000, 700)
        MainWindow.setMinimumSize(QSize(1000, 700))
        # 添加菜单栏
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setGeometry(QRect(0, 0, 1000, 21))
        self.menubar.setObjectName(u"menubar")
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuSettings = QMenu(self.menubar)
        self.menuSettings.setObjectName(u"menuSettings")
        MainWindow.setMenuBar(self.menubar)
        
        buttonFont = QFont('黑体')
        buttonFont.setPointSize(13)

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_4 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(100, 16777215))
        self.label_2.setFont(buttonFont)

        self.horizontalLayout.addWidget(self.label_2)

        self.ifaceComboBox = QComboBox(self.centralwidget)
        self.ifaceComboBox.setObjectName(u"ifaceComboBox")
        self.ifaceComboBox.setMinimumSize(QSize(150, 0))
        self.ifaceComboBox.setFixedHeight(30)
        self.ifaceComboBox.setFont(buttonFont)
        self.ifaceComboBox.setMaximumSize(QSize(150, 16777215))

        self.horizontalLayout.addWidget(self.ifaceComboBox)

        self.startPushButton = QPushButton(self.centralwidget)
        self.startPushButton.setObjectName(u"startPushButton")
        self.startPushButton.setMinimumSize(QSize(150, 0))
        self.startPushButton.setMaximumSize(QSize(200, 16777215))
        self.startPushButton.setFont(buttonFont)

        self.horizontalLayout.addWidget(self.startPushButton)

        self.stopPushButton = QPushButton(self.centralwidget)
        self.stopPushButton.setObjectName(u"stopPushButton")
        self.stopPushButton.setMinimumSize(QSize(150, 0))
        self.stopPushButton.setMaximumSize(QSize(200, 16777215))
        self.stopPushButton.setFont(buttonFont)

        self.horizontalLayout.addWidget(self.stopPushButton)

        self.resetPushButton = QPushButton(self.centralwidget)
        self.resetPushButton.setObjectName(u"resetPushButton")
        self.resetPushButton.setMinimumSize(QSize(150, 0))
        self.resetPushButton.setMaximumSize(QSize(200, 16777215))
        self.resetPushButton.setFont(buttonFont)

        self.horizontalLayout.addWidget(self.resetPushButton)

        self.horizontalSpacer = QSpacerItem(10, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setFont(buttonFont)

        self.horizontalLayout_2.addWidget(self.label)

        self.filterLineEdit = QLineEdit(self.centralwidget)
        self.filterLineEdit.setObjectName(u"filterLineEdit")
        self.filterLineEdit.setFixedHeight(26)

        self.yesPushButton = QPushButton(self.centralwidget)
        self.yesPushButton.setObjectName(u"yesPushButton")
        self.yesPushButton.setFont(buttonFont)

        self.horizontalLayout_2.addWidget(self.filterLineEdit)
        self.horizontalLayout_2.addWidget(self.yesPushButton)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.packetListTreeWidget = QTreeWidget(self.centralwidget)
        font = QFont()
        font.setPointSize(10)
        font.setBold(True)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setFont(6, font);
        __qtreewidgetitem.setFont(5, font);
        __qtreewidgetitem.setFont(4, font);
        __qtreewidgetitem.setFont(3, font);
        __qtreewidgetitem.setFont(2, font);
        __qtreewidgetitem.setFont(1, font);
        __qtreewidgetitem.setFont(0, font);
        self.packetListTreeWidget.setHeaderItem(__qtreewidgetitem)
        self.packetListTreeWidget.setObjectName(u"packetListTreeWidget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.packetListTreeWidget.sizePolicy().hasHeightForWidth())
        self.packetListTreeWidget.setSizePolicy(sizePolicy)
        self.packetListTreeWidget.setUniformRowHeights(True)  # 同一行高
        self.packetListTreeWidget.setAlternatingRowColors(True)  # 设置交替行颜色

        self.verticalLayout_4.addWidget(self.packetListTreeWidget)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(buttonFont)

        self.verticalLayout.addWidget(self.label_3)

        self.RawPlainTextEdit = QPlainTextEdit(self.centralwidget)
        self.RawPlainTextEdit.setObjectName(u"RawPlainTextEdit")
        self.RawPlainTextEdit.setEnabled(True)
        self.RawPlainTextEdit.setReadOnly(True)
        self.RawPlainTextEdit.setFont('Consolas')

        self.verticalLayout.addWidget(self.RawPlainTextEdit)


        self.horizontalLayout_3.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(buttonFont)

        self.verticalLayout_2.addWidget(self.label_4)

        self.analyseTreeWidget = QTreeWidget(self.centralwidget)
        self.analyseTreeWidget.setObjectName(u"analyseTreeWidget")
        self.analyseTreeWidget.setFont('Consolas')
        self.analyseTreeWidget.setHeaderLabels(["协议字段", "值"])

        self.verticalLayout_2.addWidget(self.analyseTreeWidget)


        self.horizontalLayout_3.addLayout(self.verticalLayout_2)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_4.addLayout(self.verticalLayout_4)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        
        # 添加菜单项
        self.actionOpen = QAction(MainWindow)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionSave = QAction(MainWindow)
        self.actionSave.setObjectName(u"actionSave")
        self.actionChangeCaptureFilter = QAction(MainWindow)
        self.actionChangeCaptureFilter.setObjectName(u"actionChangeCaptureFilter")
        self.menuFile.addAction(self.actionOpen)
        self.menuFile.addAction(self.actionSave)
        self.menuSettings.addAction(self.actionChangeCaptureFilter)
        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuSettings.menuAction())

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Packet Sniffer", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"文件", None))
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"设置", None))
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"打开", None))
        self.actionOpen.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"保存", None))
        self.actionSave.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
        self.actionChangeCaptureFilter.setText(QCoreApplication.translate("MainWindow", u"更改捕获过滤器", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u63a5\u53e3\uff1a", None))
        self.startPushButton.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u59cb\u6293\u5305", None))
        self.stopPushButton.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u6293\u5305", None))
        self.resetPushButton.setText(QCoreApplication.translate("MainWindow", u"\u6e05\u7a7a\u5217\u8868", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u663e\u793a\u8fc7\u6ee4\u5668\uff1a", None))
        self.filterLineEdit.setText("")
        self.yesPushButton.setText(QCoreApplication.translate("MainWindow", u"\u786e\u5b9a"))
        ___qtreewidgetitem = self.packetListTreeWidget.headerItem()
        ___qtreewidgetitem.setText(6, QCoreApplication.translate("MainWindow", u"Info", None));
        ___qtreewidgetitem.setText(5, QCoreApplication.translate("MainWindow", u"Length", None));
        ___qtreewidgetitem.setText(4, QCoreApplication.translate("MainWindow", u"Protocol", None));
        ___qtreewidgetitem.setText(3, QCoreApplication.translate("MainWindow", u"Destination", None));
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("MainWindow", u"Source", None));
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("MainWindow", u"Time", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("MainWindow", u"No.", None));
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u6570\u636e", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u89e3\u6790", None))
    # retranslateUi

    def show_ifaces_list(self, iface_list):
        for item in iface_list:
            self.ifaceComboBox.addItem(item['name'])

    def add_packets_to_list(self, packets):
        """
        批量将数据包添加到packetListTreeWidget中
        """
        # 获取当前总的数据包数量
        current_total_count = self.packetListTreeWidget.topLevelItemCount()
        
        items = []
        
        for i, packet in enumerate(packets):
            item = QTreeWidgetItem(self.packetListTreeWidget)
            # 设置序号
            item.setText(0, str(current_total_count + i + 1))
            
            # 设置时间
            # 处理不同格式的时间戳（从pcap文件读取的时间戳可能是EDecimal类型）
            try:
                packet_time = float(packet.time)
                dt = time.localtime(packet_time)    # 将时间戳转换为时间
                ms = int((packet_time - int(packet_time)) * 1000)
                item.setText(1, f"{time.strftime('%H:%M:%S', dt)}.{ms:03d}")
            except (ValueError, TypeError, AttributeError):
                # 如果无法解析时间戳，使用默认值
                item.setText(1, "N/A")
            
            # 提取源地址、目标地址和协议
            src = "N/A"
            dst = "N/A"
            protocol = "N/A"
            length = str(len(packet))
            info = "N/A"
            
            if 'IP' in packet:
                ip = packet['IP']
                src = ip.src
                dst = ip.dst
                protocol = ip.proto
                
                # 转换协议号为名称
                proto_map = {1: 'ICMP', 6: 'TCP', 17: 'UDP', 41: 'IPv6'}
                protocol = proto_map.get(protocol, str(protocol))
                
                if 'TCP' in packet:
                    protocol = 'TCP'
                    tcp = packet['TCP']
                    src += f":{tcp.sport}"
                    dst += f":{tcp.dport}"

                    flags = []
                    if tcp.flags & 0x02:  # SYN
                        flags.append('SYN')
                    if tcp.flags & 0x10:  # ACK
                        flags.append('ACK')
                    if tcp.flags & 0x01:  # FIN
                        flags.append('FIN')
                    if tcp.flags & 0x04:  # RST
                        flags.append('RST')
                    if tcp.flags & 0x08:  # PSH
                        flags.append('PSH')
                    if tcp.flags & 0x20:  # URG
                        flags.append('URG')
                    
                    flag_str = ','.join(flags) if flags else 'None'
                    info = f"[{flag_str}] Seq={tcp.seq}"
                    if tcp.ack:
                        info += f" Ack={tcp.ack}"
                    info += f" Win={tcp.window} Len={len(tcp.payload) if tcp.payload else 0}"

                elif 'UDP' in packet:
                    protocol = 'UDP'
                    udp = packet['UDP']
                    src += f":{udp.sport}"
                    dst += f":{udp.dport}"

                    info = f"Len={udp.len - 8}"

                elif protocol == 'ICMP':
                    protocol = 'ICMP'
                    icmp = packet['ICMP']

                    type_desc = {
                        0: "Echo (ping) reply",
                        3: "Destination unreachable",
                        5: "Redirect",
                        8: "Echo (ping) request",
                        11: "Time exceeded"
                    }.get(icmp.type, f"Type {icmp.type}")
                    info = f"{type_desc}"
                    if icmp.type in [0,8]:
                        info += f" id={icmp.id} seq={icmp.seq}"

            elif 'IPv6' in packet:
                ipv6 = packet['IPv6']
                src = ipv6.src
                dst = ipv6.dst
                protocol = ipv6.nh

                proto_map = {1: 'ICMPv6', 6: 'TCP', 17: 'UDP', 58: 'ICMPv6'}
                protocol = proto_map.get(protocol, str(protocol))
                
                if 'TCP' in packet:
                    protocol = 'TCP'
                    tcp = packet['TCP']
                    src += f":{tcp.sport}"
                    dst += f":{tcp.dport}"
                    flags = []
                    if tcp.flags & 0x02:  # SYN
                        flags.append('SYN')
                    if tcp.flags & 0x10:  # ACK
                        flags.append('ACK')
                    if tcp.flags & 0x01:  # FIN
                        flags.append('FIN')
                    if tcp.flags & 0x04:  # RST
                        flags.append('RST')
                    if tcp.flags & 0x08:  # PSH
                        flags.append('PSH')
                    if tcp.flags & 0x20:  # URG
                        flags.append('URG')
                    
                    flag_str = ','.join(flags) if flags else 'None'
                    info = f"[{flag_str}] Seq={tcp.seq}"
                    if tcp.ack:
                        info += f" Ack={tcp.ack}"
                    info += f" Win={tcp.window} Len={len(tcp.payload) if tcp.payload else 0}"
                    
                elif 'UDP' in packet:
                    protocol = 'UDP'
                    udp = packet['UDP']
                    src += f":{udp.sport}"
                    dst += f":{udp.dport}"
                    info = f"Len={udp.len - 8}"  # UDP头长度为8字节

                elif protocol == 'ICMPv6' or protocol == '58':
                    protocol = 'ICMPv6'
            elif 'ARP' in packet:
                arp = packet['ARP']
                src = arp.hwsrc
                dst = arp.hwdst
                protocol = 'ARP'

                op_desc = {
                    1: "who-has",
                    2: "is-at"
                }.get(arp.op, f"op={arp.op}")
                info = f"ARP {op_desc} {arp.pdst}"
                if arp.op == 2:  # is-at
                    info += f" ({arp.hwsrc})"
            
            # 设置源地址
            item.setText(2, src)
            
            # 设置目标地址
            item.setText(3, dst)
            
            # 设置协议
            item.setText(4, protocol)
            
            # 设置长度
            item.setText(5, length)
            
            # 设置信息
            item.setText(6, info)
            
            items.append(item)
        
        # 添加项目
        if items:
            self.packetListTreeWidget.addTopLevelItems(items)
        
        # 滚动到最新项目
        if items:
            scrollbar = self.packetListTreeWidget.verticalScrollBar()
            # 只有在用户接近底部时才自动滚动
            if scrollbar.value() >= scrollbar.maximum() - 30:
                self.packetListTreeWidget.scrollToItem(items[-1])

    def clear_packets_list(self):
        """
        清空数据包列表
        """
        self.packetListTreeWidget.clear()

    def display_packet_structure(self, packet):
        """
        在analyseTreeWidget上按层级显示数据包的分层结构
        """
        # 清空现有的树结构
        self.analyseTreeWidget.clear()
        
        # 获取数据包的所有层
        layers = []
        current_layer = packet
        while current_layer:
            layers.append(current_layer)
            current_layer = current_layer.payload if hasattr(current_layer, 'payload') else None
        
        # 为每一层创建一个顶层项
        for layer in layers:
            # 创建当前层的树节点作为顶层项
            layer_item = QTreeWidgetItem(self.analyseTreeWidget)
            layer_item.setText(0, layer.__class__.__name__)
            
            # 展开节点
            layer_item.setExpanded(True)
            
            # 添加当前层的字段信息
            # 添加当前层的字段信息
            for field in layer.fields_desc:
                field_name = field.name
                if field_name in layer.fields:
                    field_value = layer.fields[field_name]
                    # 创建字段子项
                    field_item = QTreeWidgetItem(layer_item)
                    field_item.setText(0, field_name)
                    
                    # 格式化字段值
                    if isinstance(field_value, bytes):
                        # 对于字节数据，同时显示十六进制和可打印字符
                        try:
                            hex_str = ' '.join(f'{b:02x}' for b in field_value)
                            ascii_str = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in field_value)
                            field_item.setText(1, f"{hex_str} ({ascii_str})")
                        except:
                            field_item.setText(1, str(field_value))
                    else:
                        field_item.setText(1, str(field_value))

    # 添加显示过滤器相关方法
    def apply_display_filter(self, filter_text):
        """
        应用显示过滤器
        """
        filter_text = filter_text.strip().lower()
        if not filter_text:
            # 如果过滤器为空，显示所有项目
            for i in range(self.packetListTreeWidget.topLevelItemCount()):
                item = self.packetListTreeWidget.topLevelItem(i)
                item.setHidden(False)
            return

        # 遍历所有项目并根据过滤器决定是否显示
        for i in range(self.packetListTreeWidget.topLevelItemCount()):
            item = self.packetListTreeWidget.topLevelItem(i)
            # 检查过滤器是否匹配任何列
            should_show = self._item_matches_filter(item, filter_text)
            item.setHidden(not should_show)

    def _item_matches_filter(self, item, filter_text):
        """
        检查项目是否匹配显示过滤器
        """
        # 检查所有列是否包含过滤文本
        for column in range(item.columnCount()):
            cell_text = item.text(column).lower()
            if filter_text in cell_text:
                return True
        return False

    def save_packets_to_pcap(self, packets, parent_window=None):
        """
        将数据包保存为pcap格式文件
        """
        if not packets:
            return False
            
        # 打开文件对话框让用户选择保存位置
        file_path, _ = QFileDialog.getSaveFileName(
            parent_window, 
            "保存数据包", 
            "capture.pcap", 
            "PCAP Files (*.pcap);;All Files (*)"
        )
        
        if not file_path:
            return False  # 用户取消了保存
            
        try:
            # 使用scapy的wrpcap函数保存数据包
            scapy.wrpcap(file_path, packets)
            return True
        except Exception as e:
            print(f"保存文件时出错: {e}")
            return False
            
    def load_packets_from_pcap(self, parent_window=None):
        """
        从pcap文件加载数据包
        """
        # 打开文件对话框让用户选择pcap文件
        file_path, _ = QFileDialog.getOpenFileName(
            parent_window,
            "打开数据包文件",
            "",
            "PCAP Files (*.pcap);;All Files (*)"
        )
        
        if not file_path:
            return None  # 用户取消了操作
            
        try:
            # 使用scapy的rdpcap函数读取数据包
            packets = scapy.rdpcap(file_path)
            return list(packets)
        except Exception as e:
            print(f"打开文件时出错: {e}")
            return None