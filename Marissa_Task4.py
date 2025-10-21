import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton, QLabel,
    QVBoxLayout, QGridLayout, QHBoxLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QDoubleValidator


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator")
        self._build_ui()


    def _build_ui(self):
        # Inputs
        self.num1_input = QLineEdit()
        self.num2_input = QLineEdit()
        for w, placeholder in [
            (self.num1_input, "Enter first number"),
            (self.num2_input, "Enter second number"),
        ]:
            w.setPlaceholderText(placeholder)
            w.setAlignment(Qt.AlignRight)
            validator = QDoubleValidator()
            validator.setNotation(QDoubleValidator.StandardNotation)
            w.setValidator(validator)
        self.result_label = QLabel("Result will appear here")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #333;
                background-color: #f2f2f2;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 10px;
            }
        """)
        self.add_btn = QPushButton("Add")
        self.sub_btn = QPushButton("Subtract")
        self.mul_btn = QPushButton("Multiply")
        self.div_btn = QPushButton("Divide")
        self.clear_btn = QPushButton("Clear")

        self.add_btn.clicked.connect(lambda: self.compute("+"))
        self.sub_btn.clicked.connect(lambda: self.compute("-"))
        self.mul_btn.clicked.connect(lambda: self.compute("*"))
        self.div_btn.clicked.connect(lambda: self.compute("/"))
        self.clear_btn.clicked.connect(self.clear_all)

        self.num1_input.returnPressed.connect(self.add_btn.click)
        self.num2_input.returnPressed.connect(self.add_btn.click)

        inputs_layout = QHBoxLayout()
        inputs_layout.addWidget(self.num1_input)
        inputs_layout.addWidget(self.num2_input)

        grid = QGridLayout()
        grid.addWidget(self.add_btn, 0, 0)
        grid.addWidget(self.sub_btn, 0, 1)
        grid.addWidget(self.mul_btn, 1, 0)
        grid.addWidget(self.div_btn, 1, 1)
        grid.addWidget(self.clear_btn, 2, 0, 1, 2)

        main = QVBoxLayout()
        main.addLayout(inputs_layout)
        main.addLayout(grid)
        main.addWidget(self.result_label)

        self.setLayout(main)
        self.resize(420, 240)

    def get_numbers(self):
        """
        Safely parse the two inputs as floats.
        Returns (num1, num2) or None if invalid.
        """

        t1 = self.num1_input.text().strip()
        t2 = self.num2_input.text().strip()
        if t1 == "" or t2 == "":
            self.result_label.setText("⚠️ Please fill in both numbers.")
            return None

        try:
            n1 = float(t1)
            n2 = float(t2)
            return n1, n2
        except ValueError:
            self.result_label.setText("⚠️ Please enter valid numbers!")
            return None

    def compute(self, op: str):
        nums = self.get_numbers()
        if nums is None:
            return

        n1, n2 = nums
        try:
            if op == "+":
                result = n1 + n2
            elif op == "-":
                result = n1 - n2
            elif op == "*":
                result = n1 * n2
            elif op == "/":
                if n2 == 0:
                    self.result_label.setText("❌ Error: Cannot divide by zero!")
                    return
                result = n1 / n2
            else:
                self.result_label.setText("❓ Unknown operation")
                return

            self.result_label.setText(f"Result: {result:.10g}")
        except Exception as e:
            self.result_label.setText(f"Unexpected error: {e}")

    def clear_all(self):
        self.num1_input.clear()
        self.num2_input.clear()
        self.result_label.setText("Result will appear here")
        self.num1_input.setFocus()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())
