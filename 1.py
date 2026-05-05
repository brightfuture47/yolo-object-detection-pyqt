# pip install PyQt5 ultralytics opencv-python pillow numpy
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow
)

class BasicWidgetsDemo(QMainWindow):
    """ демонстрация базовых виджетов"""
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Пример 1: базовые виджеты')
        self.setGeometry(100, 100, 500, 400)

        # Центральный виджет
        central = QWidget()
        self.setCentralWidget(central)




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BasicWidgetsDemo()
    window.show()
    sys.exit(app.exec_())