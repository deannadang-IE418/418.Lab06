import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QListWidget
)
from PySide6.QtCore import Qt

# Global order list
current_order = []  # list of (item, price) tuples

# Menu (you can modify prices)
menu = {
    "Burger": 8.99,
    "Pizza": 12.99,
    "Salad": 6.50,
    "Fries": 3.50,
    "Drink": 2.99
}

def add_to_order(item, price):
    """Add item to current order."""
    current_order.append((item, float(price)))
    update_display()

def calculate_subtotal():
    """Return sum of all prices in current_order."""
    return sum(price for _, price in current_order)

def calculate_tax(subtotal):
    """Return tax amount (6%)."""
    return subtotal * 0.06

def calculate_total():
    """Return final total (subtotal + tax)."""
    subtotal = calculate_subtotal()
    return subtotal + calculate_tax(subtotal)

def update_display():
    """Update all UI elements with current order info."""
    order_list.clear()
    for item, price in current_order:
        order_list.addItem(f"{item} — ${price:.2f}")

    subtotal = calculate_subtotal()
    tax = calculate_tax(subtotal)
    total = calculate_total()

    subtotal_lbl.setText(f"Subtotal: ${subtotal:.2f}")
    tax_lbl.setText(f"Tax (6%): ${tax:.2f}")
    total_lbl.setText(f"Total: ${total:.2f}")

def clear_order():
    """Clear the order and update display."""
    current_order.clear()
    update_display()

# --- App / Window ---
app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Quick-Serve Order")

# --- Widgets ---
# Buttons for each menu item
burger_btn = QPushButton(f"Burger (${menu['Burger']:.2f})")
pizza_btn  = QPushButton(f"Pizza (${menu['Pizza']:.2f})")
salad_btn  = QPushButton(f"Salad (${menu['Salad']:.2f})")
fries_btn  = QPushButton(f"Fries (${menu['Fries']:.2f})")
drink_btn  = QPushButton(f"Drink (${menu['Drink']:.2f})")

# Hook up click handlers
burger_btn.clicked.connect(lambda: add_to_order("Burger", menu["Burger"]))
pizza_btn.clicked.connect(lambda: add_to_order("Pizza", menu["Pizza"]))
salad_btn.clicked.connect(lambda: add_to_order("Salad", menu["Salad"]))
fries_btn.clicked.connect(lambda: add_to_order("Fries", menu["Fries"]))
drink_btn.clicked.connect(lambda: add_to_order("Drink", menu["Drink"]))

# Order display and totals
order_list = QListWidget()

subtotal_lbl = QLabel("Subtotal: $0.00")
tax_lbl = QLabel("Tax (6%): $0.00")
total_lbl = QLabel("Total: $0.00")
for lbl in (subtotal_lbl, tax_lbl, total_lbl):
    lbl.setAlignment(Qt.AlignRight)

clear_btn = QPushButton("Clear Order")
clear_btn.clicked.connect(clear_order)

# --- Layout ---
menu_row1 = QHBoxLayout()
menu_row1.addWidget(burger_btn)
menu_row1.addWidget(pizza_btn)

menu_row2 = QHBoxLayout()
menu_row2.addWidget(salad_btn)
menu_row2.addWidget(fries_btn)
menu_row2.addWidget(drink_btn)

layout = QVBoxLayout()
layout.addLayout(menu_row1)
layout.addLayout(menu_row2)
layout.addWidget(order_list)
layout.addWidget(subtotal_lbl)
layout.addWidget(tax_lbl)
layout.addWidget(total_lbl)
layout.addWidget(clear_btn)

window.setLayout(layout)
window.resize(450, 380)
window.show()

# Initialize display
update_display()

sys.exit(app.exec())
