import sys
from PySide6.QtWidgets import *


def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


def convert_to_f():
    try:
        celsius = float(celsius_input.text())    
        fahrenheit = celsius_to_fahrenheit(celsius)
        result_label.setText(f"{celsius}°C = {fahrenheit:.1f}°F")
    except ValueError:
      
        result_label.setText("Please enter a valid number")

def convert_to_c():
    try:
        fahrenheit = float(fahrenheit_input.text())
        celsius = fahrenheit_to_celsius(fahrenheit)
        result_label.setText(f"{fahrenheit}°F = {celsius:.1f}°C")
    except ValueError:
        result_label.setText("Please enter a valid number")


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Temperature Converter")


celsius_input = QLineEdit()
celsius_input.setPlaceholderText("Enter Celsius")

fahrenheit_input = QLineEdit()
fahrenheit_input.setPlaceholderText("Enter Fahrenheit")

to_f_btn = QPushButton("Convert to Fahrenheit →")
to_c_btn = QPushButton("← Convert to Celsius")

result_label = QLabel("Result will appear here")
result_label.setStyleSheet("font-size: 14px; font-weight: bold;")


to_f_btn.clicked.connect(convert_to_f)
to_c_btn.clicked.connect(convert_to_c)

layout = QVBoxLayout()
layout.addWidget(QLabel("Temperature Converter"))
layout.addWidget(celsius_input)
layout.addWidget(to_f_btn)
layout.addWidget(fahrenheit_input)
layout.addWidget(to_c_btn)
layout.addWidget(result_label)

window.setLayout(layout)
window.show()
sys.exit(app.exec())
