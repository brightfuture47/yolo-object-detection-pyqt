import sys
from ultralytics import YOLO
import cv2
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog
from PyQt5.QtGui import QPixmap, QImage

class MinimalYOLO(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Детектор объектов")
        self.setGeometry(100, 100, 900, 700)
        
        # Загружаем модель
        self.model = YOLO('yolov8n.pt')
        self.current_image = None
        
        # Кнопка загрузки
        self.load_btn = QPushButton("Загрузить картинку", self)
        self.load_btn.setGeometry(30, 30, 150, 40)
        self.load_btn.clicked.connect(self.load_image)
        
        # Кнопка распознавания
        self.detect_btn = QPushButton("Распознать", self)
        self.detect_btn.setGeometry(200, 30, 120, 40)
        self.detect_btn.clicked.connect(self.detect)
        self.detect_btn.setEnabled(False)
        
        # Место для картинки
        self.image_label = QLabel(self)
        self.image_label.setGeometry(30, 90, 840, 560)
        self.image_label.setStyleSheet("border: 1px solid gray")
        self.image_label.setText("Загрузите картинку")
        
        self.statusBar().showMessage("Готово")
    
    def load_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите файл", "", "Images (*.png *.jpg)")
        if path:
            self.current_image = cv2.imread(path)
            self.show_image(self.current_image)
            self.detect_btn.setEnabled(True)
    
    def show_image(self, img):
        # Конвертируем BGR -> RGB -> QImage
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        qt_img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qt_img)
        scaled = pixmap.scaled(self.image_label.width(), self.image_label.height(),)
        self.image_label.setPixmap(scaled)
    
    def detect(self):
        if self.current_image is None:
            return
        
        self.statusBar().showMessage("Распознаю...")
        
        # Запускаем YOLO
        results = self.model(self.current_image)
        result = results[0]
        
        # Получаем картинку с рамками
        result_img = result.plot()
        self.show_image(result_img)
        
        # Информация об объектах
        if result.boxes:
            count = len(result.boxes)
            self.statusBar().showMessage(f"Найдено объектов: {count}", 3000)
        else:
            self.statusBar().showMessage("Объектов не найдено", 3000)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MinimalYOLO()
    window.show()
    sys.exit(app.exec_())