import sys
import json

from PySide6 import QtWidgets, QtCore, QtGui


class SaveWorker(QtCore.QThread):

    autosave_finished = QtCore.Signal(bool, str)

    def __init__(self, tasks, filename="tasks.json"):
        super().__init__()

        self.tasks = tasks
        self.filename = filename

    def run(self):

        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(
                    self.tasks,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            self.autosave_finished.emit(
                True,
                "Сохранение выполнено успешно"
            )

        except Exception as e:

            self.autosave_finished.emit(
                False,
                str(e)
            )


class Window(QtWidgets.QWidget):

    tasks_changed = QtCore.Signal()

    def __init__(self):
        super().__init__()

        self.tasks = []

        self.initUi()
        self.initSignals()

        self.loadTasks()

    def initUi(self):

        self.setWindowTitle("ToDo Manager")
        self.resize(700, 500)

        self.lineEditTitle = QtWidgets.QLineEdit()
        self.lineEditTitle.setPlaceholderText("Название задачи")

        self.textEditDescription = QtWidgets.QPlainTextEdit()
        self.textEditDescription.setPlaceholderText("Описание задачи")

        self.comboPriority = QtWidgets.QComboBox()
        self.comboPriority.addItems([
            "Низкий",
            "Средний",
            "Высокий"
        ])

        self.buttonAdd = QtWidgets.QPushButton("Добавить")
        self.buttonDelete = QtWidgets.QPushButton("Удалить")
        self.buttonSave = QtWidgets.QPushButton("Сохранить")

        self.checkBoxFilter = QtWidgets.QCheckBox(
            "Показывать только невыполненные"
        )

        self.table = QtWidgets.QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "Выполнено",
            "Название",
            "Описание",
            "Приоритет"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        layoutButtons = QtWidgets.QHBoxLayout()

        layoutButtons.addWidget(self.buttonAdd)
        layoutButtons.addWidget(self.buttonDelete)
        layoutButtons.addWidget(self.buttonSave)

        layoutMain = QtWidgets.QVBoxLayout()

        layoutMain.addWidget(self.lineEditTitle)
        layoutMain.addWidget(self.textEditDescription)
        layoutMain.addWidget(self.comboPriority)

        layoutMain.addLayout(layoutButtons)

        layoutMain.addWidget(self.checkBoxFilter)
        layoutMain.addWidget(self.table)

        self.setLayout(layoutMain)

    def initSignals(self):

        self.buttonAdd.clicked.connect(self.addTask)

        self.buttonDelete.clicked.connect(self.deleteTask)

        self.buttonSave.clicked.connect(self.saveTasks)

        self.table.cellDoubleClicked.connect(
            self.toggleTaskStatus
        )

        self.checkBoxFilter.stateChanged.connect(
            self.updateTable
        )

        self.tasks_changed.connect(self.saveTasks)

    def addTask(self):

        title = self.lineEditTitle.text().strip()

        description = self.textEditDescription.toPlainText()

        priority = self.comboPriority.currentText()

        if not title:
            return

        task = {
            "title": title,
            "description": description,
            "priority": priority,
            "done": False
        }

        self.tasks.append(task)

        self.updateTable()

        self.lineEditTitle.clear()
        self.textEditDescription.clear()

        self.tasks_changed.emit()

    def deleteTask(self):

        row = self.table.currentRow()

        if row < 0:
            return

        visible_tasks = self.getVisibleTasks()

        task = visible_tasks[row]

        self.tasks.remove(task)

        self.updateTable()

        self.tasks_changed.emit()

    def toggleTaskStatus(self, row, column):

        visible_tasks = self.getVisibleTasks()

        task = visible_tasks[row]

        task["done"] = not task["done"]

        self.updateTable()

        self.tasks_changed.emit()

    def updateTable(self):

        visible_tasks = self.getVisibleTasks()

        self.table.setRowCount(len(visible_tasks))

        for row, task in enumerate(visible_tasks):

            itemDone = QtWidgets.QTableWidgetItem()

            if task["done"]:
                itemDone.setText("✔")
            else:
                itemDone.setText("")

            itemTitle = QtWidgets.QTableWidgetItem(
                task["title"]
            )

            itemDescription = QtWidgets.QTableWidgetItem(
                task["description"]
            )

            itemPriority = QtWidgets.QTableWidgetItem(
                task["priority"]
            )

            if task["done"]:

                color = QtGui.QColor(180, 255, 180)

                itemTitle.setBackground(color)
                itemDescription.setBackground(color)
                itemPriority.setBackground(color)

            self.table.setItem(row, 0, itemDone)
            self.table.setItem(row, 1, itemTitle)
            self.table.setItem(row, 2, itemDescription)
            self.table.setItem(row, 3, itemPriority)

    def getVisibleTasks(self):

        if self.checkBoxFilter.isChecked():

            return [
                task
                for task in self.tasks
                if not task["done"]
            ]

        return self.tasks

    def saveTasks(self):

        self.saveThread = SaveWorker(self.tasks)

        self.saveThread.autosave_finished.connect(
            self.onSaveFinished
        )

        self.saveThread.start()

    def loadTasks(self):

        try:

            with open("tasks.json", "r", encoding="utf-8") as file:

                self.tasks = json.load(file)

                self.updateTable()

        except Exception:
            pass

    def onSaveFinished(self, success, message):

        if success:
            print("✔", message)
        else:
            print("❌", message)


if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Window()
    window.show()

    sys.exit(app.exec())