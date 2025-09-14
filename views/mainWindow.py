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
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1000, 700)
        MainWindow.setMinimumSize(QSize(1000, 700))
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

        self.horizontalLayout.addWidget(self.label_2)

        self.ifaceComboBox = QComboBox(self.centralwidget)
        self.ifaceComboBox.setObjectName(u"ifaceComboBox")
        self.ifaceComboBox.setMinimumSize(QSize(150, 0))
        self.ifaceComboBox.setMaximumSize(QSize(150, 16777215))

        self.horizontalLayout.addWidget(self.ifaceComboBox)

        self.startPushButton = QPushButton(self.centralwidget)
        self.startPushButton.setObjectName(u"startPushButton")
        self.startPushButton.setMinimumSize(QSize(150, 0))
        self.startPushButton.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout.addWidget(self.startPushButton)

        self.stopPushButton = QPushButton(self.centralwidget)
        self.stopPushButton.setObjectName(u"stopPushButton")
        self.stopPushButton.setMinimumSize(QSize(150, 0))
        self.stopPushButton.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout.addWidget(self.stopPushButton)

        self.resetPushButton = QPushButton(self.centralwidget)
        self.resetPushButton.setObjectName(u"resetPushButton")
        self.resetPushButton.setMinimumSize(QSize(150, 0))
        self.resetPushButton.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout.addWidget(self.resetPushButton)

        self.horizontalSpacer = QSpacerItem(10, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.filterLineEdit = QLineEdit(self.centralwidget)
        self.filterLineEdit.setObjectName(u"filterLineEdit")

        self.horizontalLayout_2.addWidget(self.filterLineEdit)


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

        self.verticalLayout_4.addWidget(self.packetListTreeWidget)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.RawPlainTextEdit = QPlainTextEdit(self.centralwidget)
        self.RawPlainTextEdit.setObjectName(u"RawPlainTextEdit")
        self.RawPlainTextEdit.setEnabled(True)
        self.RawPlainTextEdit.setReadOnly(True)

        self.verticalLayout.addWidget(self.RawPlainTextEdit)


        self.horizontalLayout_3.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_2.addWidget(self.label_4)

        self.analyseTreeWidget = QTreeWidget(self.centralwidget)
        self.analyseTreeWidget.setObjectName(u"analyseTreeWidget")

        self.verticalLayout_2.addWidget(self.analyseTreeWidget)


        self.horizontalLayout_3.addLayout(self.verticalLayout_2)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_4.addLayout(self.verticalLayout_4)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Packet Sniffer", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u9009\u62e9\u7684\u63a5\u53e3\uff1a", None))
        self.startPushButton.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u59cb\u6293\u5305", None))
        self.stopPushButton.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u6293\u5305", None))
        self.resetPushButton.setText(QCoreApplication.translate("MainWindow", u"\u6e05\u7a7a\u5217\u8868", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u8fc7\u6ee4\u6761\u4ef6\uff1a", None))
        self.filterLineEdit.setText("")
        ___qtreewidgetitem = self.packetListTreeWidget.headerItem()
        ___qtreewidgetitem.setText(6, QCoreApplication.translate("MainWindow", u"Info", None));
        ___qtreewidgetitem.setText(5, QCoreApplication.translate("MainWindow", u"Length", None));
        ___qtreewidgetitem.setText(4, QCoreApplication.translate("MainWindow", u"Protocol", None));
        ___qtreewidgetitem.setText(3, QCoreApplication.translate("MainWindow", u"Destination", None));
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("MainWindow", u"Source", None));
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("MainWindow", u"Time", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("MainWindow", u"No.", None));
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u539f\u59cb\u6570\u636e", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u5df2\u89e3\u6790", None))
    # retranslateUi

    def show_ifaces_list(self, iface_list):
        for item in iface_list:
            self.ifaceComboBox.addItem(item['name'])
            