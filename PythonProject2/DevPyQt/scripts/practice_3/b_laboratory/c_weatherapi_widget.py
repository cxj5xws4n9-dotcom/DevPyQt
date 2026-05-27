"""
Реализовать виджет, который будет работать с потоком WeatherHandler из модуля a_threads

Создавать форму можно как в ручную, так и с помощью программы Designer

Форма должна содержать:
1. поле для ввода широты и долготы (после запуска потока они должны блокироваться)
2. поле для ввода времени задержки (после запуска потока оно должно блокироваться)
3. поле для вывода информации о погоде в указанных координатах
4. поток необходимо запускать и останавливать при нажатии на кнопку
"""

import sys
from PySide6 import QtWidgets, QtCore
from a_threads import WeatherHandler


class Window(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather Monitor")
        self.resize(500, 300)

        self.latEdit = QtWidgets.QLineEdit()
        self.latEdit.setPlaceholderText("Latitude (например 55.75)")

        self.lonEdit = QtWidgets.QLineEdit()
        self.lonEdit.setPlaceholderText("Longitude (например 37.61)")

        self.delayEdit = QtWidgets.QLineEdit()
        self.delayEdit.setPlaceholderText("Delay (сек)")

        self.output = QtWidgets.QPlainTextEdit()
        self.output.setReadOnly(True)

        self.btn = QtWidgets.QPushButton("Start")

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.latEdit)
        layout.addWidget(self.lonEdit)
        layout.addWidget(self.delayEdit)
        layout.addWidget(self.btn)
        layout.addWidget(self.output)

        self.setLayout(layout)

        self.thread = None

        self.btn.clicked.connect(self.toggleThread)

    def toggleThread(self):

        # STOP
        if self.thread and self.thread.isRunning():
            self.thread.stop()
            self.thread = None

            self.btn.setText("Start")

            self.latEdit.setEnabled(True)
            self.lonEdit.setEnabled(True)
            self.delayEdit.setEnabled(True)

            return

        # START
        try:
            lat = float(self.latEdit.text())
            lon = float(self.lonEdit.text())
            delay = float(self.delayEdit.text())

        except ValueError:
            self.output.appendPlainText("Ошибка: неверные координаты")
            return

        self.thread = WeatherHandler(lat, lon)

        self.thread.setDelay(delay)

        self.thread.weatherReceived.connect(self.updateWeather)
        self.thread.errorOccurred.connect(self.showError)

        self.thread.start()

        self.btn.setText("Stop")

        # блокировка полей
        self.latEdit.setEnabled(False)
        self.lonEdit.setEnabled(False)
        self.delayEdit.setEnabled(False)

    def updateWeather(self, data):

        try:
            w = data["current_weather"]

            self.output.appendPlainText(
                f"Temperature: {w['temperature']}\n"
                f"Windspeed: {w['windspeed']}\n"
                f"Weather code: {w['weathercode']}\n"
                "----------------------"
            )

        except Exception:
            self.output.appendPlainText(str(data))

    def showError(self, msg):
        self.output.appendPlainText(f"ERROR: {msg}")

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Window()
    window.show()

    sys.exit(app.exec())