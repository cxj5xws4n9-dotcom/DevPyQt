# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton
)


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Авторизация")
        self.resize(300, 200)

        self.label_login = QLabel("Логин:", self)
        self.label_login.move(20, 20)

        self.input_login = QLineEdit(self)
        self.input_login.move(100, 20)

        self.label_password = QLabel("Пароль:", self)
        self.label_password.move(20, 60)

        self.input_password = QLineEdit(self)
        self.input_password.move(100, 60)
        self.input_password.setEchoMode(QLineEdit.Password)

        self.button_login = QPushButton("Войти", self)
        self.button_login.move(100, 110)


app = QApplication(sys.argv)

window = LoginWindow()
window.show()

sys.exit(app.exec())