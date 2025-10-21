import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QTextEdit, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QDoubleValidator


class ShoppingListApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shopping List")
        self.shopping_list = []  
        self._build_ui()

 
    def _build_ui(self):

        self.item_input = QLineEdit()
        self.item_input.setPlaceholderText("Item name")

        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Price (e.g., 3.49)")
        self.price_input.setAlignment(Qt.AlignRight)

        
        price_validator = QDoubleValidator(0.0, 1e12, 2)  
        self.price_input.setValidator(price_validator)

      
        self.add_button = QPushButton("Add")
        self.clear_button = QPushButton("Clear List")

        self.add_button.clicked.connect(self.add_item)
        self.clear_button.clicked.connect(self.clear_list)

       
        self.price_input.returnPressed.connect(self.add_button.click)

        
        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setPlaceholderText("No items yet...")

       
        self.total_label = QLabel("Total: $0.00")
        self.total_label.setAlignment(Qt.AlignRight)
        self.total_label.setStyleSheet("font-size: 16px; font-weight: bold;")

  
        input_row = QHBoxLayout()
        input_row.addWidget(self.item_input)
        input_row.addWidget(self.price_input)
        input_row.addWidget(self.add_button)

        button_row = QHBoxLayout()
        button_row.addStretch(1)
        button_row.addWidget(self.clear_button)

        main = QVBoxLayout()
        main.addLayout(input_row)
        main.addWidget(self.text_area)
        main.addLayout(button_row)
        main.addWidget(self.total_label)

        self.setLayout(main)
        self.resize(480, 340)

    
    def add_item(self):
        """Get item & price from inputs, append to list, update display."""
        item = self.item_input.text().strip()
        price_text = self.price_input.text().strip()

        if not item:
            QMessageBox.warning(self, "Missing Item", "Please enter an item name.")
            return

       
        if price_text == "":
            QMessageBox.warning(self, "Invalid Input", "Price must be a number (e.g., 3.99).")
            return

        try:
            price = float(price_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Price must be a valid number.")
            return

        if price < 0:
            QMessageBox.warning(self, "Invalid Price", "Price cannot be negative.")
            return

    
        self.shopping_list.append((item, price))
        self.item_input.clear()
        self.price_input.clear()
        self.item_input.setFocus()
        self.update_display()

    def calculate_total(self):
        """Return the total price of all items."""
        return sum(price for _, price in self.shopping_list)

    def update_display(self):
        """Refresh the text area and total label."""
        if not self.shopping_list:
            self.text_area.setPlainText("No items yet...")
        else:
            lines = [f"{name} — ${price:.2f}" for name, price in self.shopping_list]
            self.text_area.setPlainText("\n".join(lines))

        total = self.calculate_total()
        self.total_label.setText(f"Total: ${total:.2f}")

    def clear_list(self):
        """Clear the shopping list and refresh display."""
        if not self.shopping_list:
            return
        self.shopping_list.clear()
        self.update_display()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShoppingListApp()
    window.show()
    sys.exit(app.exec())
