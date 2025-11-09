import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QMessageBox, QFileDialog)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QImage
import qrcode
from PIL import Image
import io


class QRCodeGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('QR 코드 생성기')
        self.setGeometry(100, 100, 500, 600)
        
        # 중앙 위젯
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 레이아웃
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # 제목
        title = QLabel('URL을 입력하여 QR 코드를 생성하세요')
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('font-size: 16px; font-weight: bold; margin: 10px;')
        layout.addWidget(title)
        
        # URL 입력 필드
        url_layout = QHBoxLayout()
        url_label = QLabel('URL:')
        url_label.setFixedWidth(50)
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText('https://example.com')
        self.url_input.returnPressed.connect(self.generate_qr)
        url_layout.addWidget(url_label)
        url_layout.addWidget(self.url_input)
        layout.addLayout(url_layout)
        
        # 생성 버튼
        self.generate_btn = QPushButton('QR 코드 생성')
        self.generate_btn.setStyleSheet('''
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 10px;
                font-size: 14px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        ''')
        self.generate_btn.clicked.connect(self.generate_qr)
        layout.addWidget(self.generate_btn)
        
        # QR 코드 표시 영역
        self.qr_label = QLabel('QR 코드가 여기에 표시됩니다')
        self.qr_label.setAlignment(Qt.AlignCenter)
        self.qr_label.setStyleSheet('''
            QLabel {
                border: 2px dashed #ccc;
                border-radius: 10px;
                padding: 20px;
                background-color: #f9f9f9;
                min-height: 300px;
            }
        ''')
        self.qr_label.setMinimumHeight(300)
        layout.addWidget(self.qr_label)
        
        # 저장 버튼
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton('이미지로 저장')
        self.save_btn.setStyleSheet('''
            QPushButton {
                background-color: #2196F3;
                color: white;
                padding: 10px;
                font-size: 14px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #0b7dda;
            }
            QPushButton:pressed {
                background-color: #0a6bc2;
            }
        ''')
        self.save_btn.clicked.connect(self.save_qr_code)
        self.save_btn.setEnabled(False)
        button_layout.addWidget(self.save_btn)
        layout.addLayout(button_layout)
        
        # 여백 추가
        layout.addStretch()
        
    def generate_qr(self):
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, '경고', 'URL을 입력해주세요.')
            return
        
        # URL 형식 검증 (간단한 검증)
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            # QR 코드 생성
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # 이미지 생성
            img = qr.make_image(fill_color="black", back_color="white")
            
            # PIL Image를 QPixmap으로 변환
            img_bytes = io.BytesIO()
            img.save(img_bytes, format='PNG')
            img_bytes.seek(0)
            
            qimage = QImage()
            qimage.loadFromData(img_bytes.read())
            pixmap = QPixmap.fromImage(qimage)
            
            # 크기 조정 (최대 400x400)
            scaled_pixmap = pixmap.scaled(400, 400, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.qr_label.setPixmap(scaled_pixmap)
            self.save_btn.setEnabled(True)
            
        except Exception as e:
            QMessageBox.critical(self, '오류', f'QR 코드 생성 중 오류가 발생했습니다:\n{str(e)}')
    
    def save_qr_code(self):
        url = self.url_input.text().strip()
        if not url:
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # 파일 저장 대화상자
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            'QR 코드 저장',
            'qrcode.png',
            'PNG Files (*.png);;All Files (*)'
        )
        
        if file_path:
            try:
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                qr.add_data(url)
                qr.make(fit=True)
                
                img = qr.make_image(fill_color="black", back_color="white")
                img.save(file_path)
                
                QMessageBox.information(self, '성공', f'QR 코드가 저장되었습니다:\n{file_path}')
            except Exception as e:
                QMessageBox.critical(self, '오류', f'파일 저장 중 오류가 발생했습니다:\n{str(e)}')


def main():
    app = QApplication(sys.argv)
    window = QRCodeGenerator()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()

