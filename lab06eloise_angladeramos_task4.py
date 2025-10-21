import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton,
    QLabel, QVBoxLayout, QGridLayout
)
from PySide6.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator (Alternative)")
        self.setFixedSize(350, 250)

        
        self.input_a = QLineEdit()
        self.input_a.setPlaceholderText("First number")

        self.input_b = QLineEdit()
        self.input_b.setPlaceholderText("Second number")

        self.result_label = QLabel("Result: ")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setStyleSheet(
            "font-size: 16px; font-weight: bold; padding: 8px; "
            "background-color: #f4f4f4; border: 1px solid #bbb; "
            "border-radius: 6px;"
        )

        
        btn_add = QPushButton("+")
        btn_sub = QPushButton("-")
        btn_mul = QPushButton("×")
        btn_div = QPushButton("÷")

        
        btn_add.clicked.connect(lambda: self.calculate("add"))
        btn_sub.clicked.connect(lambda: self.calculate("sub"))
        btn_mul.clicked.connect(lambda: self.calculate("mul"))
        btn_div.clicked.connect(lambda: self.calculate("div"))

       
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.input_a)
        main_layout.addWidget(self.input_b)

        grid = QGridLayout()
        grid.addWidget(btn_add, 0, 0)
        grid.addWidget(btn_sub, 0, 1)
        grid.addWidget(btn_mul, 1, 0)
        grid.addWidget(btn_div, 1, 1)

        main_layout.addLayout(grid)
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

    def calculate(self, operation):
        try:
            a = float(self.input_a.text())
            b = float(self.input_b.text())

            if operation == "add":
                res = a + b
            elif operation == "sub":
                res = a - b
            elif operation == "mul":
                res = a * b
            elif operation == "div":
                if b == 0:
                    self.result_label.setText("❌ Cannot divide by zero")
                    return
                res = a / b
            else:
                self.result_label.setText("Invalid operation")
                return

            self.result_label.setText(f"Result: {res}")

        except ValueError:
            self.result_label.setText("⚠️ Please enter valid numbers!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())
