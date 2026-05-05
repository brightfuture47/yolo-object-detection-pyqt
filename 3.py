import sys

# PyQt5 импорты
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel
)
from PyQt5.QtCore import Qt


class SimpleWindow(QMainWindow):
    """Простейшее окно PyQt5 для демонстрации"""

    def __init__(self):
        super().__init__()

        # Настройки окна
        self.setWindowTitle('Моё первое PyQt приложении')
        self.setGeometry(100,100, 400,300)

        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Основной layout (вертикальный)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Создаем кнопку
        self.button = QPushButton('Нажми меня!')
        self.button.clicked.connect(self.on_button_click)

        # Создаём метку для текста
        self.label = QLabel("Текст появится здесь")
        self.label.setAlignment(Qt.AlignCenter)

        # Добавляем элементы в layout
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        
        # Статус бар внизу окна
        self.statusBar().showMessage('Готов к работе')

    def on_button_click(self):
        """Слот для обработки нажатия кнопки"""
        self.label.setText('Кнопка нажата')
        self.statusBar().showMessage('Кнопка нажата', 2000) 

# Запуск приложения 
def run_simple_app():
    app = QApplication(sys.argv)
    window = SimpleWindow()
    window.show()
    sys.exit(app.exec_())

run_simple_app()