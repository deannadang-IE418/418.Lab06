import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

class TemperatureConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temperature Converter")
        self.build_ui()

    def build_ui(self):
        self.celsius_input = QLineEdit()
        self.celsius_input.setPlaceholderText("Enter °C")

        self.fahrenheit_input = QLineEdit()
        self.fahrenheit_input.setPlaceholderText("Enter °F")

        self.result_label = QLabel("Result will appear here")

        self.to_f_button = QPushButton("→ Convert to Fahrenheit")
        self.to_c_button = QPushButton("← Convert to Celsius")

        self.to_f_button.clicked.connect(self.convert_to_fahrenheit)
        self.to_c_button.clicked.connect(self.convert_to_celsius)

        input_row = QHBoxLayout()
        input_row.addWidget(self.celsius_input)
        input_row.addWidget(self.fahrenheit_input)

        button_row = QHBoxLayout()
        button_row.addWidget(self.to_c_button)
        button_row.addWidget(self.to_f_button)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Temperature Converter"))
        layout.addLayout(input_row)
        layout.addLayout(button_row)
        layout.addWidget(self.result_label)

        self.setLayout(layout)
        self.resize(400, 200)

    def convert_to_fahrenheit(self):
        text = self.celsius_input.text().strip()
        if self.is_number(text):
            c = float(text)
            f = (c * 9/5) + 32
            self.result_label.setText(f"{c:.1f}°C = {f:.1f}°F")
        else:
            self.result_label.setText("Invalid Celsius input")

    def convert_to_celsius(self):
        text = self.fahrenheit_input.text().strip()
        if self.is_number(text):
            f = float(text)
            c = (f - 32) * 5/9
            self.result_label.setText(f"{f:.1f}°F = {c:.1f}°C")
        else:
            self.result_label.setText("Invalid Fahrenheit input")

    def is_number(self, value):
        try:
            float(value)
            return True
        except ValueError:
            return False

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TemperatureConverter()
    window.show()
    sys.exit(app.exec())
