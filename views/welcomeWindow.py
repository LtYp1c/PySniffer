# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_select_interface.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QSizePolicy, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget)

class Ui_slctIfaceForm(object):
    def setupUi(self, slctIfaceForm):
        if not slctIfaceForm.objectName():
            slctIfaceForm.setObjectName(u"slctIfaceForm")
        slctIfaceForm.resize(800, 450)
        slctIfaceForm.setMinimumSize(QSize(800, 450))
        slctIfaceForm.setMaximumSize(QSize(1920, 1080))
        slctIfaceForm.setAcceptDrops(False)
        self.horizontalLayout_2 = QHBoxLayout(slctIfaceForm)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(slctIfaceForm)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(100, 0))
        font = QFont("MiSans")
        font.setPointSize(15)
        self.label_2.setFont(font)

        self.horizontalLayout.addWidget(self.label_2)

        self.CaptureFilterLine = QLineEdit(slctIfaceForm)
        self.CaptureFilterLine.setObjectName(u"CaptureFilterLine")
        self.CaptureFilterLine.setMinimumSize(QSize(610, 30))

        self.horizontalLayout.addWidget(self.CaptureFilterLine)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.label = QLabel(slctIfaceForm)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(0, 30))
        font1 = QFont("MiSans")
        font1.setPointSize(15)
        font1.setBold(False)
        font1.setKerning(True)
        self.label.setFont(font1)
        self.label.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.verticalLayout.addWidget(self.label)

        self.treeWidget = QTreeWidget(slctIfaceForm)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setFont(1, font);
        __qtreewidgetitem.setFont(0, font);
        self.treeWidget.setHeaderItem(__qtreewidgetitem)
        self.treeWidget.setObjectName(u"treeWidget")
        self.treeWidget.setMinimumSize(QSize(780, 0))
        self.treeWidget.header().setVisible(True)
        self.treeWidget.header().setCascadingSectionResizes(False)
        self.treeWidget.header().setMinimumSectionSize(100)
        self.treeWidget.header().setDefaultSectionSize(300)
        self.treeWidget.header().setHighlightSections(False)

        self.verticalLayout.addWidget(self.treeWidget)


        self.horizontalLayout_2.addLayout(self.verticalLayout)


        self.retranslateUi(slctIfaceForm)

        QMetaObject.connectSlotsByName(slctIfaceForm)
    # setupUi

    def retranslateUi(self, slctIfaceForm):
        slctIfaceForm.setWindowTitle(QCoreApplication.translate("slctIfaceForm", u"\u9009\u62e9\u7f51\u5361", None))
        self.label_2.setText(QCoreApplication.translate("slctIfaceForm", u"\u6355\u83b7\u8fc7\u6ee4\u5668\uff1a", None))
        self.label.setText(QCoreApplication.translate("slctIfaceForm", u"\u9009\u62e9\u8981\u6355\u83b7\u7684\u63a5\u53e3\uff1a", None))
        ___qtreewidgetitem = self.treeWidget.headerItem()
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("slctIfaceForm", u"\u63cf\u8ff0", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("slctIfaceForm", u"\u7f51\u5361\u540d", None));
    # retranslateUi

    # 将接口列表显示再QTreeWidget中
    def show_ifaces_list(self, iface_list):
        for iface in iface_list:
            item = QTreeWidgetItem(self.treeWidget)
            item.setText(0, iface['name'])
            item.setText(1, iface['description'])
            item.setFont(0, QFont("MiSans", 15))
            item.setFont(1, QFont("MiSans", 15))
            self.treeWidget.addTopLevelItem(item)

    # def on_item_double_clicked(self, item, column):
    #     print(f"View:双击了 {item.text(0)}")
    #     self.treeWidget.window().close()