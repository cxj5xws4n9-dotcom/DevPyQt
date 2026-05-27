import sys

from PySide6.QtWidgets import QApplication, QWidget


app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Простейшее окно")
window.resize(400, 300)

window.show()

sys.exit(app.exec())