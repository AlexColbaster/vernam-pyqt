from PySide6.QtWidgets import *
from PySide6.QtGui import QFont, QFontDatabase
import sys
import os

from algorithms import VernamCipher, FernetCipher
from file_handler import FileHandler
from style import DARK_THEME


class CryptoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Программа шифрования файлов')
        self.setFixedSize(420, 300)

        self._setup_ui()

    def _setup_ui(self):
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText('Введите ключ')
        self.key_input.setEchoMode(QLineEdit.Password)

        self.vernam_radio = QRadioButton('Вернам')
        self.fernet_radio = QRadioButton('Fernet (AES)')
        self.vernam_radio.setChecked(True)

        self.ext_input = QLineEdit()
        self.ext_input.setPlaceholderText('Расширение, например: enc')

        encrypt_btn = QPushButton('Зашифровать файл')
        decrypt_btn = QPushButton('Расшифровать файл')
        encrypt_btn.clicked.connect(self.encrypt)
        decrypt_btn.clicked.connect(self.decrypt)

        layout = QVBoxLayout()
        layout.addWidget(QLabel('Ключ'))
        layout.addWidget(self.key_input)
        layout.addWidget(QLabel('Алгоритм'))
        layout.addWidget(self.vernam_radio)
        layout.addWidget(self.fernet_radio)
        layout.addWidget(QLabel('Расширение'))
        layout.addWidget(self.ext_input)
        layout.addWidget(encrypt_btn)
        layout.addWidget(decrypt_btn)

        self.setLayout(layout)

    def encrypt(self):
        path, _ = QFileDialog.getOpenFileName(self, 'Выберите файл')
        if not path:
            return

        key = self.key_input.text()
        if not key:
            QMessageBox.critical(self, 'Ошибка', 'Ключ пустой')
            return

        data = FileHandler.read_file(path)

        try:
            if self.vernam_radio.isChecked():
                encrypted = VernamCipher.encrypt(data, key)
            else:
                encrypted = FernetCipher.encrypt(data, key)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', str(e))
            return

        out_path = f'{path}.{self.ext_input.text()}'
        FileHandler.save_file(out_path, encrypted)
        QMessageBox.information(self, 'Готово', 'Файл зашифрован')

    def decrypt(self):
        path, _ = QFileDialog.getOpenFileName(self, 'Выберите файл')
        if not path:
            return

        key = self.key_input.text()
        if not key:
            QMessageBox.critical(self, 'Ошибка', 'Ключ пустой')
            return

        data = FileHandler.read_file(path)

        try:
            if self.vernam_radio.isChecked():
                decrypted = VernamCipher.decrypt(data, key)
            else:
                decrypted = FernetCipher.decrypt(data, key)
        except Exception:
            QMessageBox.critical(self, 'Ошибка', 'Неверный ключ')
            return

        out_path = os.path.join(
            os.path.dirname(path),
            'decrypted_' + os.path.basename(path)
        ).replace('.'+self.ext_input.text(), '')
        FileHandler.save_file(out_path, decrypted)
        QMessageBox.information(self, 'Готово', 'Файл расшифрован')

if __name__ == '__main__':
    app = QApplication(sys.argv)

    font_id = QFontDatabase.addApplicationFont('fonts/Ubuntu-B.ttf')
    if font_id != -1:
        families = QFontDatabase.applicationFontFamilies(font_id)
        app.setFont(QFont(families[0], 10))

    app.setStyleSheet(DARK_THEME)

    window = CryptoApp()
    window.show()
    sys.exit(app.exec())