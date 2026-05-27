"""
Реализация программу взаимодействия виджетов друг с другом:
Форма для приложения (ui/d_eventfilter_settings_form.ui)

Программа должна обладать следующим функционалом:

1. Добавить для dial возможность установки значений кнопками клавиатуры(+ и -),
   выводить новые значения в консоль

2. Соединить между собой QDial, QSlider, QLCDNumber
   (изменение значения в одном, изменяет значения в других)

3. Для QLCDNumber сделать отображение в различных системах счисления (oct, hex, bin, dec),
   изменять формат отображаемого значения в зависимости от выбранного в comboBox параметра.

4. Сохранять значение выбранного в comboBox режима отображения
   и значение LCDNumber в QSettings, при перезапуске программы выводить
   в него соответствующие значения
"""

import sys
from PySide6 import QtWidgets, QtCore


class Window(QtWidgets.QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)


        self.settings = QtCore.QSettings("LabCompany", "LabApp")


        self.lcd_modes = {
            "hex": QtWidgets.QLCDNumber.Hex,
            "dec": QtWidgets.QLCDNumber.Dec,
            "oct": QtWidgets.QLCDNumber.Oct,
            "bin": QtWidgets.QLCDNumber.Bin,
        }

        self.initUi()
        self.initSignals()
        self.loadSettings()


    def initUi(self):

        layout = QtWidgets.QVBoxLayout()


        self.dial = QtWidgets.QDial()
        self.dial.setRange(0, 100)
        self.dial.installEventFilter(self)


        self.lcd = QtWidgets.QLCDNumber()
        self.lcd.setDigitCount(8)
        self.lcd.display(0)


        self.slider = QtWidgets.QSlider(QtCore.Qt.Horizontal)
        self.slider.setRange(0, 100)


        self.cb = QtWidgets.QComboBox()
        self.cb.addItems(["dec", "hex", "oct", "bin"])


        self.log = QtWidgets.QPlainTextEdit()
        self.log.setReadOnly(True)


        layout.addWidget(self.dial)
        layout.addWidget(self.lcd)
        layout.addWidget(self.slider)
        layout.addWidget(self.cb)
        layout.addWidget(self.log)

        self.setLayout(layout)

        self.setWindowTitle("Взаимодействие виджетов")
        self.resize(500, 400)


    def initSignals(self):

        # синхронизация
        self.dial.valueChanged.connect(self.syncFromDial)
        self.slider.valueChanged.connect(self.syncFromSlider)

        # режим отображения
        self.cb.currentTextChanged.connect(self.changeMode)


    def syncFromDial(self, value):

        self.slider.blockSignals(True)
        self.slider.setValue(value)
        self.slider.blockSignals(False)

        self.lcd.display(value)

        self.addLog(f"Dial → {value}")

    def syncFromSlider(self, value):

        self.dial.blockSignals(True)
        self.dial.setValue(value)
        self.dial.blockSignals(False)

        self.lcd.display(value)

        self.addLog(f"Slider → {value}")


    def changeMode(self, mode):

        self.lcd.setMode(self.lcd_modes[mode])

        self.addLog(f"LCD mode → {mode}")

        self.saveSettings()


    def eventFilter(self, watched, event):

        if watched == self.dial and event.type() == QtCore.QEvent.Type.KeyPress:

            if event.key() == QtCore.Qt.Key.Key_Plus:
                self.dial.setValue(self.dial.value() + 1)
                self.addLog("Key + pressed")

            elif event.key() == QtCore.Qt.Key.Key_Minus:
                self.dial.setValue(self.dial.value() - 1)
                self.addLog("Key - pressed")

        return super().eventFilter(watched, event)


    def addLog(self, text):

        time = QtCore.QTime.currentTime().toString("HH:mm:ss")
        self.log.appendPlainText(f"[{time}] {text}")


    def saveSettings(self):

        self.settings.setValue("mode", self.cb.currentText())
        self.settings.setValue("value", self.dial.value())


    def loadSettings(self):

        mode = self.settings.value("mode", "dec")
        value = int(self.settings.value("value", 0))

        self.cb.setCurrentText(mode)

        self.dial.setValue(value)
        self.slider.setValue(value)
        self.lcd.display(value)

        self.lcd.setMode(self.lcd_modes.get(mode, QtWidgets.QLCDNumber.Dec))



if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Window()
    window.show()

    sys.exit(app.exec())