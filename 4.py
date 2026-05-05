import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QTextEdit, QFileDialog
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap, QIcon
import cv2


class ImageViewerWindow(QMainWindow):
    """Окно для просмотра изображений"""
    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Просмотрщик изображений")
        self.setGeometry(100, 100, 800, 600)
        
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Основной layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Лейбл для отображения картинки
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("border: 1px solid gray; background-color: #f0f0f0;")
        self.image_label.setMinimumSize(400, 400)
        
        # Кнопки
        button_layout = QHBoxLayout()
        
        self.load_btn = QPushButton("Загрузить изображение")
        self.load_btn.clicked.connect(self.load_image)
        
        self.clear_btn = QPushButton("Очистить")
        self.clear_btn.clicked.connect(self.clear_image)
        
        button_layout.addWidget(self.load_btn)
        button_layout.addWidget(self.clear_btn)
        
        # Добавляем в main layout
        main_layout.addWidget(self.image_label)
        main_layout.addLayout(button_layout)
        
        # Переменная для хранения текущего изображения
        self.current_image = None
        
        self.statusBar().showMessage("Загрузите изображение")
    
    def load_image(self):
        """Открывает диалог выбора файла и загружает изображение"""
        # Диалог выбора файла
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Выберите изображение", 
            "", 
            "Изображения (*.png *.jpg *.jpeg *.bmp *.tiff)"
        )
        
        if file_path:
            # Загружаем изображение
            pixmap = QPixmap(file_path)
            
            # Масштабируем под размер лейбла (сохраняя пропорции)
            scaled_pixmap = pixmap.scaled(
                self.image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            
            self.image_label.setPixmap(scaled_pixmap)
            self.current_image = cv2.imread(file_path)
            self.statusBar().showMessage(f"Загружено: {file_path}")
    
    def clear_image(self):
        """Очищает отображаемое изображение"""
        self.image_label.clear()
        self.current_image = None
        self.statusBar().showMessage("Изображение очищено")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ImageViewerWindow()
    window.show()
    sys.exit(app.exec_())