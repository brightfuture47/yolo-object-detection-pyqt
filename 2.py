import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QLabel
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap


class BasicWidgetsDemo(QMainWindow):
    """ демонстрация базовых виджетов"""
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Пример 1.2: базовые виджеты')
        self.setGeometry(100, 100, 500, 400)

        # Центральный виджет
        central = QWidget()
        self.setCentralWidget(central)

        # Основной layout (вертикальный)
        layout = QVBoxLayout()
        central.setLayout(layout)

        # QLabel (метка/текст/картинка)
        label_simple = QLabel('Это обычная метка (QLabel)')
        label_simple.setStyleSheet('background-color: lightblue; padding: 5px;')

        label_big = QLabel('Метка с большим шрифтом')
        label_big.setFont(QFont("Arial", 16, QFont.Bold))

        label_html = QLabel('Метка с <b>HTML</b> <font color="red">форматированием</font>')

        label_img = QLabel()

        # Создадим простую картинку программно
        pixmap = QPixmap(100, 100)
        pixmap.fill(Qt.red)
        label_img.setPixmap(pixmap)
        label_img.setToolTip('Это красный квадрат')

        # Добавляем всё в layout
        layout.addWidget(label_simple)
        layout.addWidget(label_big)
        layout.addWidget(label_html)
        layout.addWidget(label_img)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BasicWidgetsDemo()
    window.show()
    sys.exit(app.exec_())