import sys
from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt

def add_numbers():
    try:
        num1 = float(num1_input.text())
        num2 = float(num2_input.text())
        result = num1 + num2
        result_label.setText(f"Result: {result}")
    except ValueError:
        result_label.setText("⚠️ Please enter valid numbers!")

def subtract_numbers():
    try:
        num1 = float(num1_input.text())
        num2 = float(num2_input.text())
        result = num1 - num2
        result_label.setText(f"Result: {result}")
    except ValueError:
        result_label.setText("⚠️ Please enter valid numbers!")

def multiply_numbers():
    try:
        num1 = float(num1_input.text())
        num2 = float(num2_input.text())
        result = num1 * num2
        result_label.setText(f"Result: {result}")
    except ValueError:
        result_label.setText("⚠️ Please enter valid numbers!")

def divide_numbers():
    try:
        num1 = float(num1_input.text())
        num2 = float(num2_input.text())
        if num2 == 0:
            result_label.setText("❌ Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            result_label.setText(f"Result: {result}")
    except ValueError:
        result_label.setText("⚠️ Please enter valid numbers!")

# --- App setup ---
app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Simple Calculator")

# --- Widgets ---
num1_input = QLineEdit()
num1_input.setPlaceholderText("Enter first number")

num2_input = QLineEdit()
num2_input.setPlaceholderText("Enter second number")

# Buttons
add_btn = QPushButton("Add")
subtract_btn = QPushButton("Subtract")
multiply_btn = QPushButton("Multiply")
divide_btn = QPushButton("Divide")

# --- Result Label ---
result_label = QLabel("Result will appear here")
result_label.setAlignment(Qt.AlignCenter)      # Center text
result_label.setStyleSheet("""
    QLabel {
        font-size: 18px;
        font-weight: bold;
        color: #333;
        background-color: #f2f2f2;
        border: 1px solid #ccc;
        border-radius: 5px;
        padding: 10px;
    }
""")

# --- Connect signals ---
add_btn.clicked.connect(add_numbers)
subtract_btn.clicked.connect(subtract_numbers)
multiply_btn.clicked.connect(multiply_numbers)
divide_btn.clicked.connect(divide_numbers)

# --- Layouts ---
button_layout = QHBoxLayout()
button_layout.addWidget(add_btn)
button_layout.addWidget(subtract_btn)
button_layout.addWidget(multiply_btn)
button_layout.addWidget(divide_btn)

main_layout = QVBoxLayout()
main_layout.addWidget(num1_input)
main_layout.addWidget(num2_input)
main_layout.addLayout(button_layout)
main_layout.addWidget(result_label)

window.setLayout(main_layout)
window.resize(400, 250)
window.show()

# --- Run the app ---
sys.exit(app.exec())
