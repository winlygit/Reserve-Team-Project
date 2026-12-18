# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFormLayout,
    QFrame, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QPlainTextEdit, QPushButton, QSizePolicy,
    QSpacerItem, QSpinBox, QTabWidget, QVBoxLayout,
    QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(1076, 781)
        MainWindow.setMouseTracking(False)
        self.action123 = QAction(MainWindow)
        self.action123.setObjectName(u"action123")
        self.actionz = QAction(MainWindow)
        self.actionz.setObjectName(u"actionz")
        self.actiona = QAction(MainWindow)
        self.actiona.setObjectName(u"actiona")
        self.save_cfg = QAction(MainWindow)
        self.save_cfg.setObjectName(u"save_cfg")
        self.export_cfg = QAction(MainWindow)
        self.export_cfg.setObjectName(u"export_cfg")
        self.import_cfg = QAction(MainWindow)
        self.import_cfg.setObjectName(u"import_cfg")
        self.set_bg = QAction(MainWindow)
        self.set_bg.setObjectName(u"set_bg")
        self.recov_cfg = QAction(MainWindow)
        self.recov_cfg.setObjectName(u"recov_cfg")
        self.theme_trans = QAction(MainWindow)
        self.theme_trans.setObjectName(u"theme_trans")
        self.theme_simple = QAction(MainWindow)
        self.theme_simple.setObjectName(u"theme_simple")
        self.theme_no = QAction(MainWindow)
        self.theme_no.setObjectName(u"theme_no")
        self.set_frame = QAction(MainWindow)
        self.set_frame.setObjectName(u"set_frame")
        self.about = QAction(MainWindow)
        self.about.setObjectName(u"about")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_16 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.leftpanel = QWidget(self.centralwidget)
        self.leftpanel.setObjectName(u"leftpanel")
        self.leftpanel.setMinimumSize(QSize(342, 653))
        self.verticalLayout_23 = QVBoxLayout(self.leftpanel)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.groupBox = QGroupBox(self.leftpanel)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setCheckable(False)
        self.verticalLayout_22 = QVBoxLayout(self.groupBox)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.plainTextEdit = QPlainTextEdit(self.groupBox)
        self.plainTextEdit.setObjectName(u"plainTextEdit")

        self.verticalLayout_20.addWidget(self.plainTextEdit)

        self.checkBox_ifuse = QCheckBox(self.groupBox)
        self.checkBox_ifuse.setObjectName(u"checkBox_ifuse")

        self.verticalLayout_20.addWidget(self.checkBox_ifuse)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.checkBox_useheader = QCheckBox(self.groupBox)
        self.checkBox_useheader.setObjectName(u"checkBox_useheader")

        self.horizontalLayout_21.addWidget(self.checkBox_useheader)

        self.checkBox_usetailer = QCheckBox(self.groupBox)
        self.checkBox_usetailer.setObjectName(u"checkBox_usetailer")

        self.horizontalLayout_21.addWidget(self.checkBox_usetailer)

        self.checkBox_useverify = QCheckBox(self.groupBox)
        self.checkBox_useverify.setObjectName(u"checkBox_useverify")

        self.horizontalLayout_21.addWidget(self.checkBox_useverify)


        self.verticalLayout_20.addLayout(self.horizontalLayout_21)

        self.checkBox_uselen = QCheckBox(self.groupBox)
        self.checkBox_uselen.setObjectName(u"checkBox_uselen")

        self.verticalLayout_20.addWidget(self.checkBox_uselen)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_14 = QLabel(self.groupBox)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(36, 21))

        self.horizontalLayout_22.addWidget(self.label_14)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer)

        self.text_header = QLineEdit(self.groupBox)
        self.text_header.setObjectName(u"text_header")
        self.text_header.setMinimumSize(QSize(124, 21))

        self.horizontalLayout_22.addWidget(self.text_header)


        self.verticalLayout_20.addLayout(self.horizontalLayout_22)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.label_15 = QLabel(self.groupBox)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMinimumSize(QSize(36, 21))

        self.horizontalLayout_23.addWidget(self.label_15)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_23.addItem(self.horizontalSpacer_2)

        self.text_tailer = QLineEdit(self.groupBox)
        self.text_tailer.setObjectName(u"text_tailer")
        self.text_tailer.setMinimumSize(QSize(124, 21))

        self.horizontalLayout_23.addWidget(self.text_tailer)


        self.verticalLayout_20.addLayout(self.horizontalLayout_23)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_16 = QLabel(self.groupBox)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setMinimumSize(QSize(60, 21))

        self.horizontalLayout_24.addWidget(self.label_16)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_24.addItem(self.horizontalSpacer_3)

        self.comboBox_verify = QComboBox(self.groupBox)
        self.comboBox_verify.setObjectName(u"comboBox_verify")
        self.comboBox_verify.setMinimumSize(QSize(124, 21))

        self.horizontalLayout_24.addWidget(self.comboBox_verify)


        self.verticalLayout_20.addLayout(self.horizontalLayout_24)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_17 = QLabel(self.groupBox)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(95, 21))

        self.horizontalLayout_25.addWidget(self.label_17)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_4)

        self.spinbox_numberoflen = QSpinBox(self.groupBox)
        self.spinbox_numberoflen.setObjectName(u"spinbox_numberoflen")
        self.spinbox_numberoflen.setMinimumSize(QSize(124, 21))

        self.horizontalLayout_25.addWidget(self.spinbox_numberoflen)


        self.verticalLayout_20.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_18 = QLabel(self.groupBox)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(95, 21))

        self.horizontalLayout_26.addWidget(self.label_18)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_5)

        self.comboBox_byte = QComboBox(self.groupBox)
        self.comboBox_byte.setObjectName(u"comboBox_byte")
        self.comboBox_byte.setMinimumSize(QSize(124, 21))

        self.horizontalLayout_26.addWidget(self.comboBox_byte)


        self.verticalLayout_20.addLayout(self.horizontalLayout_26)


        self.verticalLayout_21.addLayout(self.verticalLayout_20)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_21.addItem(self.verticalSpacer)

        self.btn_groupbox = QPushButton(self.groupBox)
        self.btn_groupbox.setObjectName(u"btn_groupbox")

        self.verticalLayout_21.addWidget(self.btn_groupbox)


        self.verticalLayout_22.addLayout(self.verticalLayout_21)


        self.verticalLayout_23.addWidget(self.groupBox)


        self.horizontalLayout_7.addWidget(self.leftpanel)

        self.rightpanel = QWidget(self.centralwidget)
        self.rightpanel.setObjectName(u"rightpanel")
        self.verticalLayout_14 = QVBoxLayout(self.rightpanel)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.widget_3 = QWidget(self.rightpanel)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_11 = QVBoxLayout(self.widget_3)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btn_connect = QPushButton(self.widget_3)
        self.btn_connect.setObjectName(u"btn_connect")

        self.horizontalLayout_4.addWidget(self.btn_connect)

        self.btn_refresh = QPushButton(self.widget_3)
        self.btn_refresh.setObjectName(u"btn_refresh")

        self.horizontalLayout_4.addWidget(self.btn_refresh)

        self.set_port = QComboBox(self.widget_3)
        self.set_port.setObjectName(u"set_port")

        self.horizontalLayout_4.addWidget(self.set_port)

        self.set_baud = QComboBox(self.widget_3)
        self.set_baud.setObjectName(u"set_baud")

        self.horizontalLayout_4.addWidget(self.set_baud)

        self.set_data = QComboBox(self.widget_3)
        self.set_data.setObjectName(u"set_data")

        self.horizontalLayout_4.addWidget(self.set_data)

        self.set_verify = QComboBox(self.widget_3)
        self.set_verify.setObjectName(u"set_verify")

        self.horizontalLayout_4.addWidget(self.set_verify)

        self.set_stop = QComboBox(self.widget_3)
        self.set_stop.setObjectName(u"set_stop")

        self.horizontalLayout_4.addWidget(self.set_stop)


        self.verticalLayout_11.addLayout(self.horizontalLayout_4)


        self.verticalLayout_12.addWidget(self.widget_3)

        self.line = QFrame(self.rightpanel)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_12.addWidget(self.line)


        self.verticalLayout_13.addLayout(self.verticalLayout_12)

        self.tabWidget = QTabWidget(self.rightpanel)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(11)
        self.tabWidget.setFont(font)
        self.tab_cmd = QWidget()
        self.tab_cmd.setObjectName(u"tab_cmd")
        self.horizontalLayout_5 = QHBoxLayout(self.tab_cmd)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame_1 = QFrame(self.tab_cmd)
        self.frame_1.setObjectName(u"frame_1")
        self.frame_1.setFrameShape(QFrame.Shape.Box)
        self.frame_1.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_1.setLineWidth(3)
        self.frame_1.setMidLineWidth(0)
        self.verticalLayout_2 = QVBoxLayout(self.frame_1)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_1 = QLabel(self.frame_1)
        self.label_1.setObjectName(u"label_1")
        self.label_1.setFont(font)
        self.label_1.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_1.setFrameShape(QFrame.Shape.NoFrame)
        self.label_1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.frame_1)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.input_1_target = QLineEdit(self.frame_1)
        self.input_1_target.setObjectName(u"input_1_target")

        self.horizontalLayout.addWidget(self.input_1_target)

        self.btn_1 = QPushButton(self.frame_1)
        self.btn_1.setObjectName(u"btn_1")

        self.horizontalLayout.addWidget(self.btn_1)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame_1, 0, 0, 1, 1)

        self.frame_2 = QFrame(self.tab_cmd)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.Box)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_2.setLineWidth(3)
        self.verticalLayout_4 = QVBoxLayout(self.frame_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_2 = QLabel(self.frame_2)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font)
        self.label_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_2.setFrameShape(QFrame.Shape.NoFrame)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_2)

        self.btn_2 = QPushButton(self.frame_2)
        self.btn_2.setObjectName(u"btn_2")

        self.verticalLayout_3.addWidget(self.btn_2)


        self.verticalLayout_4.addLayout(self.verticalLayout_3)


        self.gridLayout.addWidget(self.frame_2, 0, 1, 1, 1)

        self.frame_3 = QFrame(self.tab_cmd)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.Box)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_3.setLineWidth(3)
        self.verticalLayout_6 = QVBoxLayout(self.frame_3)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_3 = QLabel(self.frame_3)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)
        self.label_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_3.setFrameShape(QFrame.Shape.NoFrame)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.label_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.layout_3 = QFormLayout()
        self.layout_3.setObjectName(u"layout_3")
        self.label_5 = QLabel(self.frame_3)
        self.label_5.setObjectName(u"label_5")

        self.layout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.input_3_a = QLineEdit(self.frame_3)
        self.input_3_a.setObjectName(u"input_3_a")

        self.layout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_3_a)

        self.label_6 = QLabel(self.frame_3)
        self.label_6.setObjectName(u"label_6")

        self.layout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.input_3_b = QLineEdit(self.frame_3)
        self.input_3_b.setObjectName(u"input_3_b")

        self.layout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input_3_b)

        self.label_7 = QLabel(self.frame_3)
        self.label_7.setObjectName(u"label_7")

        self.layout_3.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.input_3_n = QLineEdit(self.frame_3)
        self.input_3_n.setObjectName(u"input_3_n")

        self.layout_3.setWidget(2, QFormLayout.ItemRole.FieldRole, self.input_3_n)


        self.horizontalLayout_2.addLayout(self.layout_3)

        self.btn_3 = QPushButton(self.frame_3)
        self.btn_3.setObjectName(u"btn_3")

        self.horizontalLayout_2.addWidget(self.btn_3)


        self.verticalLayout_5.addLayout(self.horizontalLayout_2)


        self.verticalLayout_6.addLayout(self.verticalLayout_5)


        self.gridLayout.addWidget(self.frame_3, 1, 0, 1, 1)

        self.frame_4 = QFrame(self.tab_cmd)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.Box)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_4.setLineWidth(3)
        self.verticalLayout_8 = QVBoxLayout(self.frame_4)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_4 = QLabel(self.frame_4)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font)
        self.label_4.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_4.setFrameShape(QFrame.Shape.NoFrame)
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.label_4)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.label_8 = QLabel(self.frame_4)
        self.label_8.setObjectName(u"label_8")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_8)

        self.input_4_a = QLineEdit(self.frame_4)
        self.input_4_a.setObjectName(u"input_4_a")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_4_a)

        self.label_9 = QLabel(self.frame_4)
        self.label_9.setObjectName(u"label_9")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_9)

        self.input_4_b = QLineEdit(self.frame_4)
        self.input_4_b.setObjectName(u"input_4_b")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input_4_b)


        self.horizontalLayout_3.addLayout(self.formLayout_2)

        self.btn_4 = QPushButton(self.frame_4)
        self.btn_4.setObjectName(u"btn_4")

        self.horizontalLayout_3.addWidget(self.btn_4)


        self.verticalLayout_7.addLayout(self.horizontalLayout_3)


        self.verticalLayout_8.addLayout(self.verticalLayout_7)


        self.gridLayout.addWidget(self.frame_4, 1, 1, 1, 1)


        self.verticalLayout_9.addLayout(self.gridLayout)

        self.frame_5 = QFrame(self.tab_cmd)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(640, 266))
        self.frame_5.setFrameShape(QFrame.Shape.Box)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_5.setLineWidth(3)
        self.verticalLayout_15 = QVBoxLayout(self.frame_5)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_10 = QLabel(self.frame_5)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMaximumSize(QSize(16777215, 25))
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout_10.addWidget(self.label_10)

        self.frame_show = QFrame(self.frame_5)
        self.frame_show.setObjectName(u"frame_show")
        self.frame_show.setMinimumSize(QSize(610, 180))
        self.frame_show.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_show.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_10.addWidget(self.frame_show)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_angle = QLabel(self.frame_5)
        self.label_angle.setObjectName(u"label_angle")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_angle.sizePolicy().hasHeightForWidth())
        self.label_angle.setSizePolicy(sizePolicy1)
        self.label_angle.setMaximumSize(QSize(16777215, 25))
        self.label_angle.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_6.addWidget(self.label_angle)

        self.label_speed = QLabel(self.frame_5)
        self.label_speed.setObjectName(u"label_speed")
        sizePolicy1.setHeightForWidth(self.label_speed.sizePolicy().hasHeightForWidth())
        self.label_speed.setSizePolicy(sizePolicy1)
        self.label_speed.setMaximumSize(QSize(16777215, 25))
        self.label_speed.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_6.addWidget(self.label_speed)


        self.verticalLayout_10.addLayout(self.horizontalLayout_6)


        self.verticalLayout_15.addLayout(self.verticalLayout_10)


        self.verticalLayout_9.addWidget(self.frame_5)


        self.horizontalLayout_5.addLayout(self.verticalLayout_9)

        self.tabWidget.addTab(self.tab_cmd, "")
        self.tab_assistant = QWidget()
        self.tab_assistant.setObjectName(u"tab_assistant")
        self.horizontalLayout_20 = QHBoxLayout(self.tab_assistant)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.text_log = QPlainTextEdit(self.tab_assistant)
        self.text_log.setObjectName(u"text_log")

        self.verticalLayout_19.addWidget(self.text_log)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.text_tx = QLineEdit(self.tab_assistant)
        self.text_tx.setObjectName(u"text_tx")

        self.horizontalLayout_19.addWidget(self.text_tx)

        self.btn_tx = QPushButton(self.tab_assistant)
        self.btn_tx.setObjectName(u"btn_tx")
        self.btn_tx.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_19.addWidget(self.btn_tx)

        self.btn_clear = QPushButton(self.tab_assistant)
        self.btn_clear.setObjectName(u"btn_clear")
        self.btn_clear.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_19.addWidget(self.btn_clear)

        self.label_12 = QLabel(self.tab_assistant)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_19.addWidget(self.label_12)

        self.set_tx = QComboBox(self.tab_assistant)
        self.set_tx.setObjectName(u"set_tx")
        self.set_tx.setMinimumSize(QSize(0, 0))
        self.set_tx.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_19.addWidget(self.set_tx)

        self.label_13 = QLabel(self.tab_assistant)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_19.addWidget(self.label_13)

        self.set_rx = QComboBox(self.tab_assistant)
        self.set_rx.setObjectName(u"set_rx")
        self.set_rx.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_19.addWidget(self.set_rx)


        self.verticalLayout_19.addLayout(self.horizontalLayout_19)

        self.frame_dataframe = QFrame(self.tab_assistant)
        self.frame_dataframe.setObjectName(u"frame_dataframe")
        self.frame_dataframe.setFrameShape(QFrame.Shape.Box)
        self.frame_dataframe.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_dataframe.setLineWidth(3)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_dataframe)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.label_11 = QLabel(self.frame_dataframe)
        self.label_11.setObjectName(u"label_11")

        self.verticalLayout_18.addWidget(self.label_11)

        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.tx_data1 = QLineEdit(self.frame_dataframe)
        self.tx_data1.setObjectName(u"tx_data1")
        self.tx_data1.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_8.addWidget(self.tx_data1)

        self.tx_btn1 = QPushButton(self.frame_dataframe)
        self.tx_btn1.setObjectName(u"tx_btn1")
        self.tx_btn1.setMinimumSize(QSize(35, 20))
        self.tx_btn1.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_8.addWidget(self.tx_btn1)

        self.tx_data1_11 = QLineEdit(self.frame_dataframe)
        self.tx_data1_11.setObjectName(u"tx_data1_11")
        self.tx_data1_11.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_8.addWidget(self.tx_data1_11)

        self.tx_btn1_11 = QPushButton(self.frame_dataframe)
        self.tx_btn1_11.setObjectName(u"tx_btn1_11")
        self.tx_btn1_11.setMinimumSize(QSize(35, 20))
        self.tx_btn1_11.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_8.addWidget(self.tx_btn1_11)


        self.verticalLayout_17.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.tx_data1_2 = QLineEdit(self.frame_dataframe)
        self.tx_data1_2.setObjectName(u"tx_data1_2")
        self.tx_data1_2.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_9.addWidget(self.tx_data1_2)

        self.tx_btn1_2 = QPushButton(self.frame_dataframe)
        self.tx_btn1_2.setObjectName(u"tx_btn1_2")
        self.tx_btn1_2.setMinimumSize(QSize(35, 20))
        self.tx_btn1_2.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_9.addWidget(self.tx_btn1_2)

        self.tx_data1_12 = QLineEdit(self.frame_dataframe)
        self.tx_data1_12.setObjectName(u"tx_data1_12")
        self.tx_data1_12.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_9.addWidget(self.tx_data1_12)

        self.tx_btn1_12 = QPushButton(self.frame_dataframe)
        self.tx_btn1_12.setObjectName(u"tx_btn1_12")
        self.tx_btn1_12.setMinimumSize(QSize(35, 20))
        self.tx_btn1_12.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_9.addWidget(self.tx_btn1_12)


        self.verticalLayout_17.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.tx_data1_3 = QLineEdit(self.frame_dataframe)
        self.tx_data1_3.setObjectName(u"tx_data1_3")
        self.tx_data1_3.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_10.addWidget(self.tx_data1_3)

        self.tx_btn1_3 = QPushButton(self.frame_dataframe)
        self.tx_btn1_3.setObjectName(u"tx_btn1_3")
        self.tx_btn1_3.setMinimumSize(QSize(35, 20))
        self.tx_btn1_3.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_10.addWidget(self.tx_btn1_3)

        self.tx_data1_13 = QLineEdit(self.frame_dataframe)
        self.tx_data1_13.setObjectName(u"tx_data1_13")
        self.tx_data1_13.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_10.addWidget(self.tx_data1_13)

        self.tx_btn1_13 = QPushButton(self.frame_dataframe)
        self.tx_btn1_13.setObjectName(u"tx_btn1_13")
        self.tx_btn1_13.setMinimumSize(QSize(35, 20))
        self.tx_btn1_13.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_10.addWidget(self.tx_btn1_13)


        self.verticalLayout_17.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.tx_data1_4 = QLineEdit(self.frame_dataframe)
        self.tx_data1_4.setObjectName(u"tx_data1_4")
        self.tx_data1_4.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_11.addWidget(self.tx_data1_4)

        self.tx_btn1_4 = QPushButton(self.frame_dataframe)
        self.tx_btn1_4.setObjectName(u"tx_btn1_4")
        self.tx_btn1_4.setMinimumSize(QSize(35, 20))
        self.tx_btn1_4.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_11.addWidget(self.tx_btn1_4)

        self.tx_data1_14 = QLineEdit(self.frame_dataframe)
        self.tx_data1_14.setObjectName(u"tx_data1_14")
        self.tx_data1_14.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_11.addWidget(self.tx_data1_14)

        self.tx_btn1_14 = QPushButton(self.frame_dataframe)
        self.tx_btn1_14.setObjectName(u"tx_btn1_14")
        self.tx_btn1_14.setMinimumSize(QSize(35, 20))
        self.tx_btn1_14.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_11.addWidget(self.tx_btn1_14)


        self.verticalLayout_17.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.tx_data1_5 = QLineEdit(self.frame_dataframe)
        self.tx_data1_5.setObjectName(u"tx_data1_5")
        self.tx_data1_5.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_12.addWidget(self.tx_data1_5)

        self.tx_btn1_5 = QPushButton(self.frame_dataframe)
        self.tx_btn1_5.setObjectName(u"tx_btn1_5")
        self.tx_btn1_5.setMinimumSize(QSize(35, 20))
        self.tx_btn1_5.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_12.addWidget(self.tx_btn1_5)

        self.tx_data1_15 = QLineEdit(self.frame_dataframe)
        self.tx_data1_15.setObjectName(u"tx_data1_15")
        self.tx_data1_15.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_12.addWidget(self.tx_data1_15)

        self.tx_btn1_15 = QPushButton(self.frame_dataframe)
        self.tx_btn1_15.setObjectName(u"tx_btn1_15")
        self.tx_btn1_15.setMinimumSize(QSize(35, 20))
        self.tx_btn1_15.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_12.addWidget(self.tx_btn1_15)


        self.verticalLayout_17.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.tx_data1_6 = QLineEdit(self.frame_dataframe)
        self.tx_data1_6.setObjectName(u"tx_data1_6")
        self.tx_data1_6.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_13.addWidget(self.tx_data1_6)

        self.tx_btn1_6 = QPushButton(self.frame_dataframe)
        self.tx_btn1_6.setObjectName(u"tx_btn1_6")
        self.tx_btn1_6.setMinimumSize(QSize(35, 20))
        self.tx_btn1_6.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_13.addWidget(self.tx_btn1_6)

        self.tx_data1_16 = QLineEdit(self.frame_dataframe)
        self.tx_data1_16.setObjectName(u"tx_data1_16")
        self.tx_data1_16.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_13.addWidget(self.tx_data1_16)

        self.tx_btn1_16 = QPushButton(self.frame_dataframe)
        self.tx_btn1_16.setObjectName(u"tx_btn1_16")
        self.tx_btn1_16.setMinimumSize(QSize(35, 20))
        self.tx_btn1_16.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_13.addWidget(self.tx_btn1_16)


        self.verticalLayout_17.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.tx_data1_7 = QLineEdit(self.frame_dataframe)
        self.tx_data1_7.setObjectName(u"tx_data1_7")
        self.tx_data1_7.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_14.addWidget(self.tx_data1_7)

        self.tx_btn1_7 = QPushButton(self.frame_dataframe)
        self.tx_btn1_7.setObjectName(u"tx_btn1_7")
        self.tx_btn1_7.setMinimumSize(QSize(35, 20))
        self.tx_btn1_7.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_14.addWidget(self.tx_btn1_7)

        self.tx_data1_17 = QLineEdit(self.frame_dataframe)
        self.tx_data1_17.setObjectName(u"tx_data1_17")
        self.tx_data1_17.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_14.addWidget(self.tx_data1_17)

        self.tx_btn1_17 = QPushButton(self.frame_dataframe)
        self.tx_btn1_17.setObjectName(u"tx_btn1_17")
        self.tx_btn1_17.setMinimumSize(QSize(35, 20))
        self.tx_btn1_17.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_14.addWidget(self.tx_btn1_17)


        self.verticalLayout_17.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.tx_data1_8 = QLineEdit(self.frame_dataframe)
        self.tx_data1_8.setObjectName(u"tx_data1_8")
        self.tx_data1_8.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_15.addWidget(self.tx_data1_8)

        self.tx_btn1_8 = QPushButton(self.frame_dataframe)
        self.tx_btn1_8.setObjectName(u"tx_btn1_8")
        self.tx_btn1_8.setMinimumSize(QSize(35, 20))
        self.tx_btn1_8.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_15.addWidget(self.tx_btn1_8)

        self.tx_data1_18 = QLineEdit(self.frame_dataframe)
        self.tx_data1_18.setObjectName(u"tx_data1_18")
        self.tx_data1_18.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_15.addWidget(self.tx_data1_18)

        self.tx_btn1_18 = QPushButton(self.frame_dataframe)
        self.tx_btn1_18.setObjectName(u"tx_btn1_18")
        self.tx_btn1_18.setMinimumSize(QSize(35, 20))
        self.tx_btn1_18.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_15.addWidget(self.tx_btn1_18)


        self.verticalLayout_17.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.tx_data1_9 = QLineEdit(self.frame_dataframe)
        self.tx_data1_9.setObjectName(u"tx_data1_9")
        self.tx_data1_9.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_16.addWidget(self.tx_data1_9)

        self.tx_btn1_9 = QPushButton(self.frame_dataframe)
        self.tx_btn1_9.setObjectName(u"tx_btn1_9")
        self.tx_btn1_9.setMinimumSize(QSize(35, 20))
        self.tx_btn1_9.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_16.addWidget(self.tx_btn1_9)

        self.tx_data1_19 = QLineEdit(self.frame_dataframe)
        self.tx_data1_19.setObjectName(u"tx_data1_19")
        self.tx_data1_19.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_16.addWidget(self.tx_data1_19)

        self.tx_btn1_19 = QPushButton(self.frame_dataframe)
        self.tx_btn1_19.setObjectName(u"tx_btn1_19")
        self.tx_btn1_19.setMinimumSize(QSize(35, 20))
        self.tx_btn1_19.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_16.addWidget(self.tx_btn1_19)


        self.verticalLayout_17.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.tx_data1_10 = QLineEdit(self.frame_dataframe)
        self.tx_data1_10.setObjectName(u"tx_data1_10")
        self.tx_data1_10.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_17.addWidget(self.tx_data1_10)

        self.tx_btn1_10 = QPushButton(self.frame_dataframe)
        self.tx_btn1_10.setObjectName(u"tx_btn1_10")
        self.tx_btn1_10.setMinimumSize(QSize(35, 20))
        self.tx_btn1_10.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_17.addWidget(self.tx_btn1_10)

        self.tx_data1_20 = QLineEdit(self.frame_dataframe)
        self.tx_data1_20.setObjectName(u"tx_data1_20")
        self.tx_data1_20.setMinimumSize(QSize(270, 20))

        self.horizontalLayout_17.addWidget(self.tx_data1_20)

        self.tx_btn1_20 = QPushButton(self.frame_dataframe)
        self.tx_btn1_20.setObjectName(u"tx_btn1_20")
        self.tx_btn1_20.setMinimumSize(QSize(35, 20))
        self.tx_btn1_20.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_17.addWidget(self.tx_btn1_20)


        self.verticalLayout_17.addLayout(self.horizontalLayout_17)


        self.verticalLayout_18.addLayout(self.verticalLayout_17)


        self.horizontalLayout_18.addLayout(self.verticalLayout_18)


        self.verticalLayout_19.addWidget(self.frame_dataframe)


        self.horizontalLayout_20.addLayout(self.verticalLayout_19)

        self.tabWidget.addTab(self.tab_assistant, "")

        self.verticalLayout_13.addWidget(self.tabWidget)


        self.verticalLayout_14.addLayout(self.verticalLayout_13)


        self.horizontalLayout_7.addWidget(self.rightpanel)

        self.horizontalLayout_7.setStretch(0, 1)
        self.horizontalLayout_7.setStretch(1, 2)

        self.verticalLayout_16.addLayout(self.horizontalLayout_7)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menuBar = QMenuBar(MainWindow)
        self.menuBar.setObjectName(u"menuBar")
        self.menuBar.setGeometry(QRect(0, 0, 1076, 21))
        self.menu = QMenu(self.menuBar)
        self.menu.setObjectName(u"menu")
        self.menu_2 = QMenu(self.menuBar)
        self.menu_2.setObjectName(u"menu_2")
        self.menu_3 = QMenu(self.menuBar)
        self.menu_3.setObjectName(u"menu_3")
        self.menu_4 = QMenu(self.menuBar)
        self.menu_4.setObjectName(u"menu_4")
        MainWindow.setMenuBar(self.menuBar)

        self.menuBar.addAction(self.menu.menuAction())
        self.menuBar.addAction(self.menu_2.menuAction())
        self.menuBar.addAction(self.menu_3.menuAction())
        self.menuBar.addAction(self.menu_4.menuAction())
        self.menu_2.addAction(self.save_cfg)
        self.menu_2.addAction(self.export_cfg)
        self.menu_2.addAction(self.import_cfg)
        self.menu_2.addAction(self.recov_cfg)
        self.menu_3.addAction(self.set_bg)
        self.menu_3.addAction(self.set_frame)
        self.menu_4.addAction(self.about)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u98ce\u5e06\u63a7\u5236\u7cfb\u7edf", None))
        self.action123.setText(QCoreApplication.translate("MainWindow", u"\u63a7\u5236\u6a21\u5f0f-\u9ed8\u8ba4", None))
        self.actionz.setText(QCoreApplication.translate("MainWindow", u"\u8c03\u8bd5\u6a21\u5f0f", None))
        self.actiona.setText(QCoreApplication.translate("MainWindow", u"\u4e32\u53e3\u52a9\u624b", None))
        self.save_cfg.setText(QCoreApplication.translate("MainWindow", u"\u4fdd\u5b58\u914d\u7f6e", None))
#if QT_CONFIG(shortcut)
        self.save_cfg.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
#endif // QT_CONFIG(shortcut)
        self.export_cfg.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u51fa\u914d\u7f6e", None))
#if QT_CONFIG(shortcut)
        self.export_cfg.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+E", None))
#endif // QT_CONFIG(shortcut)
        self.import_cfg.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u5165\u914d\u7f6e", None))
#if QT_CONFIG(shortcut)
        self.import_cfg.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+I", None))
#endif // QT_CONFIG(shortcut)
        self.set_bg.setText(QCoreApplication.translate("MainWindow", u"\u8bbe\u7f6e\u80cc\u666f", None))
        self.recov_cfg.setText(QCoreApplication.translate("MainWindow", u"\u6062\u590d\u9ed8\u8ba4\u914d\u7f6e", None))
        self.theme_trans.setText(QCoreApplication.translate("MainWindow", u"\u534a\u900f\u660e", None))
        self.theme_simple.setText(QCoreApplication.translate("MainWindow", u"\u6781\u7b80", None))
        self.theme_no.setText(QCoreApplication.translate("MainWindow", u"\u4e0d\u900f\u660e", None))
        self.set_frame.setText(QCoreApplication.translate("MainWindow", u"\u5e27\u8bbe\u7f6e", None))
        self.about.setText(QCoreApplication.translate("MainWindow", u"\u5173\u4e8e", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u5e27\u914d\u7f6e\uff08\u5168\u5c40\u6709\u6548\uff09", None))
        self.plainTextEdit.setPlainText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u662f\u5426\u5bf9\u5e27\u8fdb\u884c\u5305\u88c5\uff08\u5fc5\u8bfb\uff09\n"
"\u5305\u88c5\u540e\u7684\u683c\u5f0f\u5982\u4e0b\uff1a\n"
"   [\u5e27\u5934] +[LEN] + [\u6570\u636e] + [\u6821\u9a8c] + [\u5e27\u5c3e]\n"
"\n"
"\u5e27\u5934\u5e27\u5c3e\uff0cLEN\u5b57\u6bb5\uff0c\u6821\u9a8c\u5747\u4e3a\u53ef\u9009\u9879\n"
"\u53ef\u5b9a\u4e49\u7684\u5e27\u5934\u5e27\u5c3e\u8bf7\u91c7\u752816\u8fdb\u5236\u8f93\u5165\n"
"\u5b57\u8282\u6570\u7531\u8f6f\u4ef6\u81ea\u52a8\u8ba1\u7b97\n"
"LEN\u5b57\u6bb5\u8868\u793a\u7684\u662f\u6570\u636e\u957f\u5ea6\uff0c\u7531\u8f6f\u4ef6\u81ea\u52a8\u8ba1\u7b97\n"
"LEN\u5b57\u6bb5\u7684\u5b57\u8282\u6570\u9700\u8981\u7528\u6237\u81ea\u884c\u8ba1\u7b97\uff0c\u5fc5\u987b\u8d85\u8fc7\u5e27\u957f\uff0c1\u5b57\u8282\u6700\u5927\u5e27\u957f255\n"
"\u6821\u9a8c\u9ed8\u8ba4\u53ea\u6709\u4e00\u5b57\u8282\uff0c\u7528\u6237\u65e0\u6cd5\u4fee\u6539\uff0c\u76ee\u524d\u63d0\u4f9bXOR,SUM,CRC\u4e09\u79cd\u6821\u9a8c\u65b9\u5f0f\uff0c\u5177\u4f53\u7b97\u6cd5\u53c2\u8003\u9876\u90e8\u83dc\u5355"
                        "\u680f\u4f7f\u7528\u8bf4\u660e\n"
"\n"
"", None))
        self.checkBox_ifuse.setText(QCoreApplication.translate("MainWindow", u"\u662f\u5426\u542f\u7528\u5e27\u5305\u88c5\uff08\u82e5\u542f\u7528\u4e0b\u5217\u8bbe\u7f6e\u52a1\u5fc5\u52fe\u9009\uff09", None))
        self.checkBox_useheader.setText(QCoreApplication.translate("MainWindow", u"\u542f\u7528\u5e27\u5934", None))
        self.checkBox_usetailer.setText(QCoreApplication.translate("MainWindow", u"\u542f\u7528\u5e27\u5c3e", None))
        self.checkBox_useverify.setText(QCoreApplication.translate("MainWindow", u"\u542f\u7528\u6821\u9a8c", None))
        self.checkBox_uselen.setText(QCoreApplication.translate("MainWindow", u"\u542f\u7528LEN\u5b57\u6bb5", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"\u5e27\u5934\uff1a", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"\u5e27\u5c3e\uff1a", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"\u6821\u9a8c\u65b9\u5f0f\uff1a", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"LEN\u5b57\u6bb5\u5b57\u8282\u6570\uff1a", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"LEN\u5b57\u6bb5\u5b57\u8282\u5e8f\uff1a", None))
        self.btn_groupbox.setText(QCoreApplication.translate("MainWindow", u"\u786e\u8ba4", None))
        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5", None))
        self.btn_refresh.setText(QCoreApplication.translate("MainWindow", u"\u5237\u65b0", None))
        self.set_port.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u7aef\u53e3\uff1a", None))
        self.set_baud.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u6ce2\u7279\u7387\uff1a", None))
        self.set_data.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u6570\u636e\u4f4d\uff1a", None))
        self.set_verify.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u6821\u9a8c\u4f4d", None))
        self.set_stop.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u4f4d", None))
        self.label_1.setText(QCoreApplication.translate("MainWindow", u"\u6307\u4ee41\uff1a\u8f93\u5165\u76ee\u6807\u89d2\u5ea6", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u76ee\u6807\u89d2\u5ea6\uff1a", None))
        self.input_1_target.setText("")
        self.input_1_target.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8bf7\u8f93\u5165\u76ee\u6807\u89d2\u5ea645~135", None))
        self.btn_1.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u6307\u4ee42\uff1a\u5f00\u59cb\u904d\u5386", None))
        self.btn_2.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u59cb\u904d\u5386", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u6307\u4ee43\uff1a\u8f93\u5165\u89d2\u5ea6\u548c\u6446\u52a8\u6b21\u6570", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"A\uff1a", None))
        self.input_3_a.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8d77\u59cb\u89d2", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"B\uff1a", None))
        self.input_3_b.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7ec8\u6b62\u89d2", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"N\uff1a", None))
        self.input_3_n.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u6446\u52a8\u6b21\u6570", None))
        self.btn_3.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u6307\u4ee44\uff1a\u8f93\u5165\u59cb\u672b\u89d2\u5ea6", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"A:", None))
        self.input_4_a.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8d77\u59cb\u89d2", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"B\uff1a", None))
        self.input_4_b.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7ec8\u6b62\u89d2", None))
        self.btn_4.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"\u98ce\u5e06\u72b6\u6001\u5b9e\u65f6\u6a21\u62df", None))
        self.label_angle.setText(QCoreApplication.translate("MainWindow", u"\u89d2\u5ea6\uff1a", None))
        self.label_speed.setText(QCoreApplication.translate("MainWindow", u"\u89d2\u901f\u5ea6\uff1a", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_cmd), QCoreApplication.translate("MainWindow", u"\u6307\u4ee4\u63a7\u5236\u6a21\u5f0f", None))
        self.text_log.setDocumentTitle("")
        self.text_log.setPlainText("")
        self.btn_tx.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001", None))
        self.btn_clear.setText(QCoreApplication.translate("MainWindow", u"\u6e05\u7a7a", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001\uff1a", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"\u63a5\u6536\uff1a", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"\u6570\u636e\u5e27\u81ea\u5b9a\u4e49", None))
        self.tx_btn1.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_11.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_2.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_12.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_3.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_13.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_4.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_14.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_5.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_15.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_6.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_16.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_7.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_17.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_8.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_18.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_9.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_19.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_10.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tx_btn1_20.setText(QCoreApplication.translate("MainWindow", u"TX", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_assistant), QCoreApplication.translate("MainWindow", u"\u4e32\u53e3\u52a9\u624b", None))
        self.menu.setTitle("")
        self.menu_2.setTitle(QCoreApplication.translate("MainWindow", u"\u6587\u4ef6", None))
        self.menu_3.setTitle(QCoreApplication.translate("MainWindow", u"\u8bbe\u7f6e", None))
        self.menu_4.setTitle(QCoreApplication.translate("MainWindow", u"\u4f7f\u7528\u8bf4\u660e", None))
    # retranslateUi

