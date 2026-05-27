from PySide6.QtWidgets import QWidget, QMessageBox

from ui.login import Ui_Form


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Создаём объект интерфейса
        self.ui = Ui_Form()

        # Подключаем интерфейс к окну
        self.ui.setupUi(self)

        # Подключаем кнопку
        self.ui.pushButton.clicked.connect(self.login)

    def login(self):

        # Получаем текст из полей ввода
        username = self.ui.lineEdit.text()
        password = self.ui.lineEdit_2.text()

        # Показываем сообщение
        QMessageBox.information(
            self,
            "Информация",
            f"Логин: {username}\nПароль: {password}"
        )