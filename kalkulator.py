import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QMessageBox
)
from PySide6.QtCore import Qt


class Kalkulator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kalkulator")
        self.resize(350, 300)

        self.init_ui()
        self.apply_style()

    def init_ui(self):
        layout = QVBoxLayout()

        # Input 1
        layout.addWidget(QLabel("Angka Pertama"))
        self.input1 = QLineEdit()
        layout.addWidget(self.input1)

        # Operasi
        layout.addWidget(QLabel("Operasi"))
        self.operation = QComboBox()
        self.operation.addItems(["+", "-", "×", "÷"])
        layout.addWidget(self.operation)

        # Input 2
        layout.addWidget(QLabel("Angka Kedua"))
        self.input2 = QLineEdit()
        layout.addWidget(self.input2)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red;")
        layout.addWidget(self.error_label)

        # Tombol
        self.btn_hitung = QPushButton("Hitung (Enter)")
        self.btn_clear = QPushButton("Clear (Esc)")
        layout.addWidget(self.btn_hitung)
        layout.addWidget(self.btn_clear)

        # Output
        self.result_label = QLabel("Hasil: —")
        self.result_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

        # Event
        self.input1.textChanged.connect(self.validate_input)
        self.input2.textChanged.connect(self.validate_input)
        self.btn_hitung.clicked.connect(self.hitung)
        self.btn_clear.clicked.connect(self.clear)

        self.btn_hitung.setEnabled(False)

    # ================= VALIDASI =================
    def is_number(self, text):
        try:
            float(text)
            return True
        except:
            return False

    def validate_input(self):
        val1 = self.input1.text()
        val2 = self.input2.text()

        valid1 = self.is_number(val1)
        valid2 = self.is_number(val2)

        # Border merah jika error
        self.input1.setStyleSheet("" if valid1 or val1 == "" else "border: 2px solid red;")
        self.input2.setStyleSheet("" if valid2 or val2 == "" else "border: 2px solid red;")

        # Error message
        if (val1 and not valid1) or (val2 and not valid2):
            self.error_label.setText("⚠ Input harus berupa angka")
        else:
            self.error_label.setText("")

        # Enable tombol
        self.btn_hitung.setEnabled(valid1 and valid2)

    # ================= HITUNG =================
    def hitung(self):
        a = float(self.input1.text())
        b = float(self.input2.text())
        op = self.operation.currentText()

        try:
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "×":
                result = a * b
            elif op == "÷":
                result = a / b

            self.result_label.setText(f"Hasil: {result}")
        except Exception as e:
            self.result_label.setText("Error")

    # ================= CLEAR =================
    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.result_label.setText("Hasil: —")
        self.error_label.setText("")
        self.btn_hitung.setEnabled(False)

    # ================= SHORTCUT =================
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            if self.btn_hitung.isEnabled():
                self.hitung()
        elif event.key() == Qt.Key_Escape:
            self.clear()

    # ================= KONFIRMASI EXIT =================
    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()

    # ================= STYLE =================
    def apply_style(self):
        self.setStyleSheet("""
            QWidget {
                background: #f5f6fa;
                font-size: 14px;
            }

            QLineEdit {
                padding: 6px;
                border: 1px solid #ccc;
                border-radius: 5px;
            }

            QPushButton {
                padding: 8px;
                border-radius: 5px;
            }

            QPushButton:enabled {
                background-color: #3498db;
                color: white;
            }

            QPushButton:disabled {
                background-color: #bdc3c7;
                color: white;
            }

            QLabel {
                margin-top: 5px;
            }
        """)


# ================= RUN =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Kalkulator()
    window.show()
    sys.exit(app.exec())