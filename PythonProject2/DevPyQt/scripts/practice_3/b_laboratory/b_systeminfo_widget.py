"""
Реализовать виджет, который будет работать с потоком SystemInfo из модуля a_threads

Создавать форму можно как в ручную, так и с помощью программы Designer

Форма должна содержать:
1. поле для ввода времени задержки
2. поле для вывода информации о загрузке CPU
3. поле для вывода информации о загрузке RAM
4. поток необходимо запускать сразу при старте приложения
5. установку времени задержки сделать "горячей", т.е. поток должен сразу
реагировать на изменение времени задержки
"""
import sys
from PySide6 import QtWidgets, QtCore
from a_threads import SystemInfo   # твой поток


class Window(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("System Info Monitor")
        self.resize(400, 200)

        self.delayEdit = QtWidgets.QLineEdit()
        self.delayEdit.setPlaceholderText("Delay (sec), например 1")

        self.labelCPU = QtWidgets.QLabel("CPU: -")
        self.labelRAM = QtWidgets.QLabel("RAM: -")

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.delayEdit)
        layout.addWidget(self.labelCPU)
        layout.addWidget(self.labelRAM)

        self.setLayout(layout)

        self.thread = SystemInfo()

        # сигнал от потока
        self.thread.systemInfoReceived.connect(self.updateData)

        # старт сразу при запуске
        self.thread.start()

        self.delayEdit.textChanged.connect(self.changeDelay)

    def updateData(self, data):

        cpu, ram = data

        self.labelCPU.setText(f"CPU: {cpu}%")
        self.labelRAM.setText(f"RAM: {ram}%")

    def changeDelay(self, text):

        try:
            value = float(text)
            if value <= 0:
                return

            self.thread.delay = value   # ВАЖНО: без перезапуска потока

        except ValueError:
            pass

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Window()
    window.show()

    sys.exit(app.exec())