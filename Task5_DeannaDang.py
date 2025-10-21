import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QListWidget, QMessageBox
)

# Global shopping list
shopping_list = []  # list of item names
prices = []         # list of floats (prices)

def add_item():
    """Get item & price from inputs, append to lists, update display."""
    item = item_input.text().strip()
    price_text = price_input.text().strip()

    if not item:
        QMessageBox.warning(window, "Missing Item", "Please enter an item name.")
        return

    # --- ✅ Explicit check for numeric price ---
    if not price_text.replace(".", "", 1).isdigit():
        QMessageBox.warning(window, "Invalid Input", "Price must be a number (e.g., 3.99).")
        return

    try:
        price = float(price_text)
        if price < 0:
            QMessageBox.warning(window, "Invalid Price", "Price cannot be negative.")
            return
    except ValueError:
        QMessageBox.warning(window, "Invalid Input", "Price must be a valid number.")
        return

    shopping_list.append(item)
    prices.append(price)

    # Clear inputs for next entry
    item_input.clear()
    price_input.clear()
    item_input.setFocus()

    update_display()

def calculate_total():
    """Return the total price of all items."""
    return sum(prices)

def update_display():
    """Refresh the list widget and total label."""
    list_widget.clear()
    for name, price in zip(shopping_list, prices):
        list_widget.addItem(f"{name} — ${price:.2f}")

    total = calculate_total()
    total_label.setText(f"Total: ${total:.2f}")

# --- Create UI ---
app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Shopping List")

# Inputs
item_input = QLineEdit()
item_input.setPlaceholderText("Item name")

price_input = QLineEdit()
price_input.setPlaceholderText("Price (e.g., 3.49)")

# Buttons
add_button = QPushButton("Add")
add_button.clicked.connect(add_item)

# Display
list_widget = QListWidget()
total_label = QLabel("Total: $0.00")

# Layouts
input_row = QHBoxLayout()
input_row.addWidget(item_input)
input_row.addWidget(price_input)
input_row.addWidget(add_button)

layout = QVBoxLayout()
layout.addLayout(input_row)
layout.addWidget(list_widget)
layout.addWidget(total_label)

window.setLayout(layout)
window.resize(420, 300)
window.show()

# Run app
sys.exit(app.exec())
