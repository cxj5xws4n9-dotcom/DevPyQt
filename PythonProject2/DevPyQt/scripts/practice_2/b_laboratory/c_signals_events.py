"""
Реализация программу проверки состояния окна:
Форма для приложения (ui/c_signals_events_form.ui)

Программа должна обладать следующим функционалом:

1. Возможность перемещения окна по заданным координатам.
2. Возможность получения параметров экрана (вывод производить в plainTextEdit + добавлять время).
    * Кол-во экранов
    * Текущий основной монитор
    * Разрешение экрана
    * На каком экране окно находится
    * Размеры окна
    * Минимальные размеры окна
    * Текущее положение (координаты) окна
    * Координаты центра приложения
    * Отслеживание состояния окна (свернуто/развёрнуто/активно/отображено)
3. Возможность отслеживания состояния окна (вывод производить в консоль + добавлять время).
    * При перемещении окна выводить его старую и новую позицию
    * При изменении размера окна выводить его новый размер
"""

import sys
from datetime import datetime

from PySide6 import QtWidgets, QtGui, QtCore


class Window(QtWidgets.QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.old_pos = self.pos()
        self.old_size = self.size()

        self.init_ui()

        # включаем отслеживание событий окна
        self.setMouseTracking(True)

        self.setWindowTitle("Состояние окна")
        self.resize(600, 400)



    def init_ui(self):

        # кнопки управления координатами
        self.lineEditX = QtWidgets.QLineEdit()
        self.lineEditX.setPlaceholderText("X")

        self.lineEditY = QtWidgets.QLineEdit()
        self.lineEditY.setPlaceholderText("Y")

        self.btnMove = QtWidgets.QPushButton("Переместить окно")

        layoutMove = QtWidgets.QHBoxLayout()
        layoutMove.addWidget(self.lineEditX)
        layoutMove.addWidget(self.lineEditY)
        layoutMove.addWidget(self.btnMove)

        # лог
        self.log = QtWidgets.QPlainTextEdit()
        self.log.setReadOnly(True)

        # основной layout
        layoutMain = QtWidgets.QVBoxLayout()
        layoutMain.addLayout(layoutMove)
        layoutMain.addWidget(self.log)

        self.setLayout(layoutMain)

        # сигналы
        self.btnMove.clicked.connect(self.move_window)



    def add_log(self, text: str):
        """Добавление строки с временем"""
        time = datetime.now().strftime("%H:%M:%S")
        self.log.appendPlainText(f"[{time}] {text}")



    def move_window(self):
        """Перемещение окна по координатам"""

        try:
            x = int(self.lineEditX.text())
            y = int(self.lineEditY.text())
        except ValueError:
            self.add_log("Ошибка: введите числа")
            return

        self.move(x, y)



    def keyPressEvent(self, event: QtGui.QKeyEvent):

        if event.key() == QtCore.Qt.Key_F1:
            self.print_screen_info()

    def print_screen_info(self):

        screens = QtWidgets.QApplication.screens()

        current_screen = self.screen()

        geometry = self.geometry()
        center = geometry.center()

        self.add_log("===== ИНФОРМАЦИЯ О СИСТЕМЕ =====")

        self.add_log(f"Количество экранов: {len(screens)}")
        self.add_log(f"Основной экран: {QtWidgets.QApplication.primaryScreen().name()}")
        self.add_log(f"Текущий экран: {current_screen.name()}")
        self.add_log(f"Разрешение экрана: {current_screen.size().width()}x{current_screen.size().height()}")

        self.add_log(f"Размер окна: {self.width()}x{self.height()}")
        self.add_log(f"Минимальный размер: {self.minimumWidth()}x{self.minimumHeight()}")

        self.add_log(f"Позиция окна: x={self.x()}, y={self.y()}")
        self.add_log(f"Центр окна: x={center.x()}, y={center.y()}")

        # состояние окна
        state = self.windowState()

        if state == QtCore.Qt.WindowMinimized:
            self.add_log("Состояние: свернуто")
        elif state == QtCore.Qt.WindowMaximized:
            self.add_log("Состояние: развернуто")
        elif state == QtCore.Qt.WindowActive:
            self.add_log("Состояние: активно")
        else:
            self.add_log("Состояние: отображено")



    def moveEvent(self, event: QtGui.QMoveEvent):
        """Отслеживание перемещения окна"""

        new_pos = self.pos()

        self.add_log(
            f"Перемещение окна: {self.old_pos.x()},{self.old_pos.y()} → {new_pos.x()},{new_pos.y()}"
        )

        self.old_pos = new_pos

        super().moveEvent(event)

    def resizeEvent(self, event: QtGui.QResizeEvent):
        """Отслеживание изменения размера окна"""

        new_size = self.size()

        self.add_log(
            f"Изменение размера: {self.old_size.width()}x{self.old_size.height()} → "
            f"{new_size.width()}x{new_size.height()}"
        )

        self.old_size = new_size

        super().resizeEvent(event)


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
