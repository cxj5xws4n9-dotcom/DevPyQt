"""
Модуль в котором содержаться потоки Qt
"""

import time

import psutil
import requests
from PySide6 import QtCore, QtWidgets


class SystemInfo(QtCore.QThread):
    systemInfoReceived = QtCore.Signal(list)  # TODO Создайте экземпляр класса Signal и передайте ему в конструктор тип данных передаваемого значения (в текущем случае list)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.delay = 1
        self.__status = True# TODO создайте атрибут класса self.delay = None, для управлением задержкой получения данных

    def stop(self):
        self.__status = False

    def run(self):
        # TODO переопределить метод run

        while self.__status:
            # TODO Запустите бесконечный цикл получения информации о системе
            cpu_value = psutil.cpu_percent(interval=None)  # TODO с помощью вызова функции cpu_percent() в пакете psutil получите загрузку CPU
            ram_value = psutil.virtual_memory().percent  # TODO с помощью вызова функции virtual_memory().percent в пакете psutil получите загрузку RAM

            self.systemInfoReceived.emit([cpu_value, ram_value])  # TODO с помощью метода .emit передайте в виде списка данные о загрузке CPU и RAM

            time.sleep(self.delay)  # TODO с помощью функции .sleep() приостановите выполнение цикла на время self.delay


class WeatherHandler(QtCore.QThread):

    weatherReceived = QtCore.Signal(dict)
    errorOccurred = QtCore.Signal(str)

    # TODO Пропишите сигналы, которые считаете нужными

    def __init__(self, lat, lon, parent=None):
        super().__init__(parent)

        self.__api_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        self.__delay = 10
        self.__status = False

    def setDelay(self, delay):
        """
        Метод для установки времени задержки обновления сайта

        :param delay: время задержки обновления информации о доступности сайта
        :return: None
        """

        self.__delay = delay

    def stop(self):
        self.__status = False

    def run(self):

        self.__status = True# TODO настройте метод для корректной работы

        while self.__status:

            try:
                response = requests.get(self.__api_url, timeout=5)
                data = response.json()

                # отправляем данные в UI
                self.weatherReceived.emit(data)

            except Exception as e:
                self.errorOccurred.emit(str(e))
                break

            time.sleep(self.__delay)
            # TODO Примерный код ниже
            """
            response = requests.get(self.__api_url)
            data = response.json()
            ваш_сигнал.emit(data)
            sleep(delay)
            """
class Window(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("System Monitor + Weather")
        self.resize(400, 300)

        # UI
        self.labelCPU = QtWidgets.QLabel("CPU: -")
        self.labelRAM = QtWidgets.QLabel("RAM: -")

        self.btnStart = QtWidgets.QPushButton("Start System Info")

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.labelCPU)
        layout.addWidget(self.labelRAM)
        layout.addWidget(self.btnStart)

        self.setLayout(layout)

        # thread
        self.thread = None

        # signals
        self.btnStart.clicked.connect(self.startThread)

    def startThread(self):

        if self.thread is None:

            self.thread = SystemInfo()
            self.thread.systemInfoReceived.connect(self.updateLabels)
            self.thread.start()

            self.btnStart.setText("Running...")

    def updateLabels(self, data):

        cpu, ram = data

        self.labelCPU.setText(f"CPU: {cpu}%")
        self.labelRAM.setText(f"RAM: {ram}%")

if __name__ == "__main__":

    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    exit(app.exec())