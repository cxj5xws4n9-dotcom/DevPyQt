"""
Файл для повторения темы QThread

Напомнить про работу с QThread.

Предлагается создать небольшое приложение, которое будет с помощью модуля request
получать доступность того или иного сайта (возвращать из потока status_code сайта).

Поработать с сигналами, которые возникают при запуске/остановке потока,
передать данные в поток (в данном случае url),
получить данные из потока (статус код сайта),
попробовать управлять потоком (запуск, остановка).

Опционально поработать с валидацией url
"""
import time
import traceback
import requests

from PySide6 import QtWidgets, QtCore



class MainThread(QtCore.QThread):

    checked = QtCore.Signal(int)

    def __init__(self, url, delay=1, parent=None):
        super().__init__(parent)

        self.url = url
        self.__status = False
        self.__delay = delay

    def stop(self):
        self.__status = False

    def setDelay(self, delay):
        self.__delay = delay

    def run(self):

        self.__status = True

        while self.__status:
            try:
                r = requests.get(self.url, timeout=3)
                self.checked.emit(r.status_code)

                self.sleep(self.__delay)

            except Exception as e:
                self.checked.emit(-1)
                print("Error:", e)
                break



class Window(QtWidgets.QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.thread = None

        self.__initUi()
        self.__initSignals()


    def __initUi(self):

        self.setWindowTitle("QThread + Requests")
        self.resize(600, 400)

        self.lineEditUrl = QtWidgets.QLineEdit()
        self.lineEditUrl.setPlaceholderText("Введите URL (https://example.com)")

        self.pushButtonHandle = QtWidgets.QPushButton("Старт")
        self.pushButtonHandle.setCheckable(True)

        self.plainTextEditLog = QtWidgets.QPlainTextEdit()
        self.plainTextEditLog.setReadOnly(True)

        layoutTop = QtWidgets.QHBoxLayout()
        layoutTop.addWidget(self.lineEditUrl)
        layoutTop.addWidget(self.pushButtonHandle)

        layoutMain = QtWidgets.QVBoxLayout()
        layoutMain.addLayout(layoutTop)
        layoutMain.addWidget(self.plainTextEditLog)

        self.setLayout(layoutMain)


    def __initSignals(self):

        self.pushButtonHandle.clicked.connect(self.__toggleThread)


    def __toggleThread(self, checked):

        # смена текста кнопки
        self.pushButtonHandle.setText("Стоп" if checked else "Старт")

        # STOP
        if not checked:

            if self.thread:
                self.thread.stop()
                self.thread.quit()
                self.thread.wait()

                self.thread = None

            self.appendLog("Поток остановлен")

            return

        # START
        url = self.lineEditUrl.text().strip()

        if not url:
            self.appendLog("Ошибка: пустой URL")
            self.pushButtonHandle.setChecked(False)
            self.pushButtonHandle.setText("Старт")
            return

        self.thread = MainThread(url)

        self.thread.started.connect(
            lambda: self.appendLog("Поток запущен")
        )

        self.thread.checked.connect(
            lambda code: self.appendLog(f"HTTP status: {code}")
        )

        self.thread.finished.connect(
            lambda: self.appendLog("Thread finished")
        )

        self.thread.start()


    def appendLog(self, text):

        self.plainTextEditLog.appendPlainText(
            f"{time.ctime()} >>> {text}"
        )



if __name__ == "__main__":

    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()