# pip install PyQt5 ultralytics opencv-python pillow numpy
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QLabel
from PyQt5.QtWidgets import QMainWindow

app = QApplication(sys.argv)

root = QMainWindow()

root.setWindowTitle('Первый пример')

txt = QLabel('Hello, world!', parent=root)

root.show()

sys.exit(app.exec_())