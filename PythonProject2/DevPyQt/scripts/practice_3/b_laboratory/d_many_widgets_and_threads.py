"""
Реализовать окно, которое будет объединять в себе сразу два предыдущих виджета
"""
import sys
from PySide6 import QtWidgets, QtCore

from a_threads import SystemInfo, WeatherHandler


class Window(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("System + Weather Monitor")
        self.resize(600, 400)

        self.cpuLabel = QtWidgets.QLabel("CPU: -")
        self.ramLabel = QtWidgets.QLabel("RAM: -")

        self.systemBlock = QtWidgets.QGroupBox("System Info")
        sysLayout = QtWidgets.QVBoxLayout()
        sysLayout.addWidget(self.cpuLabel)
        sysLayout.addWidget(self.ramLabel)
        self.systemBlock.setLayout(sysLayout)

        self.latEdit = QtWidgets.QLineEdit()
        self.latEdit.setPlaceholderText("Latitude")

        self.lonEdit = QtWidgets.QLineEdit()
        self.lonEdit.setPlaceholderText("Longitude")

        self.delayEdit = QtWidgets.QLineEdit()
        self.delayEdit.setPlaceholderText("Delay (sec)")

        self.weatherOutput = QtWidgets.QPlainTextEdit()
        self.weatherOutput.setReadOnly(True)

        self.weatherBtn = QtWidgets.QPushButton("Start Weather")

        weatherLayout = QtWidgets.QVBoxLayout()
        weatherLayout.addWidget(self.latEdit)
        weatherLayout.addWidget(self.lonEdit)
        weatherLayout.addWidget(self.delayEdit)
        weatherLayout.addWidget(self.weatherBtn)
        weatherLayout.addWidget(self.weatherOutput)

        self.weatherBlock = QtWidgets.QGroupBox("Weather")
        self.weatherBlock.setLayout(weatherLayout)

        mainLayout = QtWidgets.QVBoxLayout()
        mainLayout.addWidget(self.systemBlock)
        mainLayout.addWidget(self.weatherBlock)

        self.setLayout(mainLayout)

        self.systemThread = SystemInfo()
        self.weatherThread = None

        self.systemThread.systemInfoReceived.connect(self.updateSystem)
        self.systemThread.start()   # старт сразу

        self.weatherBtn.clicked.connect(self.toggleWeather)


    def updateSystem(self, data):
        cpu, ram = data
        self.cpuLabel.setText(f"CPU: {cpu}%")
        self.ramLabel.setText(f"RAM: {ram}%")


    def toggleWeather(self):

        # STOP
        if self.weatherThread and self.weatherThread.isRunning():
            self.weatherThread.stop()
            self.weatherThread = None

            self.weatherBtn.setText("Start Weather")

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
            self.weatherOutput.appendPlainText("Ошибка: неверные данные")
            return

        self.weatherThread = WeatherHandler(lat, lon)
        self.weatherThread.setDelay(delay)

        self.weatherThread.weatherReceived.connect(self.updateWeather)
        self.weatherThread.errorOccurred.connect(self.showError)

        self.weatherThread.start()

        self.weatherBtn.setText("Stop Weather")

        self.latEdit.setEnabled(False)
        self.lonEdit.setEnabled(False)
        self.delayEdit.setEnabled(False)

    def updateWeather(self, data):

        try:
            w = data["current_weather"]

            self.weatherOutput.appendPlainText(
                f"Temp: {w['temperature']}\n"
                f"Wind: {w['windspeed']}\n"
                f"Code: {w['weathercode']}\n"
                "-------------------"
            )

        except Exception:
            self.weatherOutput.appendPlainText(str(data))

    def showError(self, msg):
        self.weatherOutput.appendPlainText(f"ERROR: {msg}")


if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Window()
    window.show()

    sys.exit(app.exec())