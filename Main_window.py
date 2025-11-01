# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindowdsIALb.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setStyleSheet(u"background-color: rgb(170, 0, 0);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.titulo1 = QLabel(self.centralwidget)
        self.titulo1.setObjectName(u"titulo1")
        self.titulo1.setGeometry(QRect(310, 0, 271, 61))
        font = QFont()
        font.setFamilies([u"Stencil"])
        font.setPointSize(12)
        self.titulo1.setFont(font)
        self.titulo1.setStyleSheet(u"\n"
"background-color: rgb(170, 0, 0);")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(100, 70, 221, 444))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.nombre_cliente = QLabel(self.verticalLayoutWidget)
        self.nombre_cliente.setObjectName(u"nombre_cliente")
        self.nombre_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout.addWidget(self.nombre_cliente)

        self.introduce_nombre = QTextEdit(self.verticalLayoutWidget)
        self.introduce_nombre.setObjectName(u"introduce_nombre")
        self.introduce_nombre.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout.addWidget(self.introduce_nombre)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.apellido_cliente = QLabel(self.verticalLayoutWidget)
        self.apellido_cliente.setObjectName(u"apellido_cliente")
        self.apellido_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_2.addWidget(self.apellido_cliente)

        self.introduce_apellido = QTextEdit(self.verticalLayoutWidget)
        self.introduce_apellido.setObjectName(u"introduce_apellido")
        self.introduce_apellido.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_2.addWidget(self.introduce_apellido)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.lesion_cliente = QLabel(self.verticalLayoutWidget)
        self.lesion_cliente.setObjectName(u"lesion_cliente")
        self.lesion_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_3.addWidget(self.lesion_cliente)

        self.introduce_lesion_2 = QTextEdit(self.verticalLayoutWidget)
        self.introduce_lesion_2.setObjectName(u"introduce_lesion_2")
        self.introduce_lesion_2.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_3.addWidget(self.introduce_lesion_2)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.dni_cliente = QLabel(self.verticalLayoutWidget)
        self.dni_cliente.setObjectName(u"dni_cliente")
        self.dni_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_4.addWidget(self.dni_cliente)

        self.introduce_dni = QTextEdit(self.verticalLayoutWidget)
        self.introduce_dni.setObjectName(u"introduce_dni")
        self.introduce_dni.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_4.addWidget(self.introduce_dni)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.dia_de_alta_cliente = QLabel(self.verticalLayoutWidget)
        self.dia_de_alta_cliente.setObjectName(u"dia_de_alta_cliente")
        self.dia_de_alta_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.dia_de_alta_cliente)

        self.introduce_dia_de_alta = QTextEdit(self.verticalLayoutWidget)
        self.introduce_dia_de_alta.setObjectName(u"introduce_dia_de_alta")
        self.introduce_dia_de_alta.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.introduce_dia_de_alta)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.estudiosm_cliente = QLabel(self.verticalLayoutWidget)
        self.estudiosm_cliente.setObjectName(u"estudiosm_cliente")
        self.estudiosm_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_6.addWidget(self.estudiosm_cliente)

        self.introduce_estudiosm = QTextEdit(self.verticalLayoutWidget)
        self.introduce_estudiosm.setObjectName(u"introduce_estudiosm")
        self.introduce_estudiosm.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_6.addWidget(self.introduce_estudiosm)


        self.verticalLayout.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.art_cliente = QLabel(self.verticalLayoutWidget)
        self.art_cliente.setObjectName(u"art_cliente")
        self.art_cliente.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_7.addWidget(self.art_cliente)

        self.introduce_art = QTextEdit(self.verticalLayoutWidget)
        self.introduce_art.setObjectName(u"introduce_art")
        self.introduce_art.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_7.addWidget(self.introduce_art)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.boton_agregar = QPushButton(self.centralwidget)
        self.boton_agregar.setObjectName(u"boton_agregar")
        self.boton_agregar.setGeometry(QRect(330, 520, 79, 24))
        font1 = QFont()
        font1.setFamilies([u"Tahoma"])
        self.boton_agregar.setFont(font1)
        self.boton_agregar.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.titulo1.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:14pt; font-weight:700; font-style:italic;\">Gestor de Clientes ART</span></p></body></html>", None))
        self.nombre_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Nombre del Cliente:</span></p></body></html>", None))
        self.apellido_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Apellido del Cliente:</span></p></body></html>", None))
        self.lesion_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Lesion:</span></p></body></html>", None))
        self.dni_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Documento:</span></p></body></html>", None))
        self.dia_de_alta_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Dia de Alta Medica:</span></p></body></html>", None))
        self.estudiosm_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">Estudios Medicos:</span></p></body></html>", None))
        self.art_cliente.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700;\">ART del cliente:</span></p></body></html>", None))
#if QT_CONFIG(whatsthis)
        self.boton_agregar.setWhatsThis(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-weight:700; font-style:italic;\">Enter</span></p></body></html>", None))
#endif // QT_CONFIG(whatsthis)
        self.boton_agregar.setText(QCoreApplication.translate("MainWindow", u"Agregar", None))
    # retranslateUi

