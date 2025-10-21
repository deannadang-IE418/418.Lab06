# FINAL TASK 
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QTextEdit
)
from PySide6.QtCore import Qt


order = []  
MENU = {
    "Burger": 8.99,
    "Pizza": 12.99,
    "Salad": 6.50,
    "Fries": 3.50,
    "Drink": 2.99
}
TAX_RATE = 0.06


def add_to_order(item, price):
    order.append((item, float(price)))
    update_display()

def calculate_subtotal():
    return sum(p for _, p in order)

def calculate_tax(subtotal):
    return subtotal * TAX_RATE

def calculate_total():
    s = calculate_subtotal()
    return s + calculate_tax(s)

def clear_order():
    order.clear()
    update_display()

def update_display():

    if order:
        lines = [f"{i+1}. {n}  -  ${p:.2f}" for i, (n, p) in enumerate(order)]
        order_view.setPlainText("\n".join(lines))
    else:
        order_view.setPlainText("(no items)")


    s = calculate_subtotal()
    t = calculate_tax(s)
    tot = s + t
    subtotal_lbl.setText(f"Subtotal: ${s:.2f}")
    tax_lbl.setText(f"Tax (6%): ${t:.2f}")
    total_lbl.setText(f"Total: ${tot:.2f}")

app = QApplication(sys.argv)
win = QWidget()
win.setWindowTitle("Cafeteria Kiosk — Orders")
win.resize(480, 420)

btn_burger = QPushButton(f"Burger  ${MENU['Burger']:.2f}")
btn_pizza  = QPushButton(f"Pizza   ${MENU['Pizza']:.2f}")
btn_salad  = QPushButton(f"Salad   ${MENU['Salad']:.2f}")
btn_fries  = QPushButton(f"Fries   ${MENU['Fries']:.2f}")
btn_drink  = QPushButton(f"Drink   ${MENU['Drink']:.2f}")

btn_burger.clicked.connect(lambda: add_to_order("Burger", MENU["Burger"]))
btn_pizza.clicked.connect(lambda: add_to_order("Pizza", MENU["Pizza"]))
btn_salad.clicked.connect(lambda: add_to_order("Salad", MENU["Salad"]))
btn_fries.clicked.connect(lambda: add_to_order("Fries", MENU["Fries"]))
btn_drink.clicked.connect(lambda: add_to_order("Drink", MENU["Drink"]))

order_view = QTextEdit()
order_view.setReadOnly(True)
order_view.setPlaceholderText("(no items)")

subtotal_lbl = QLabel("Subtotal: $0.00")
tax_lbl = QLabel("Tax (6%): $0.00")
total_lbl = QLabel("Total: $0.00")
for lbl in (subtotal_lbl, tax_lbl, total_lbl):
    lbl.setAlignment(Qt.AlignRight)

clear_btn = QPushButton("Clear Order")
clear_btn.clicked.connect(clear_order)

row1 = QHBoxLayout()
row1.addWidget(btn_burger)
row1.addWidget(btn_pizza)

row2 = QHBoxLayout()
row2.addWidget(btn_salad)
row2.addWidget(btn_fries)
row2.addWidget(btn_drink)

totals = QVBoxLayout()
totals.addWidget(subtotal_lbl)
totals.addWidget(tax_lbl)
totals.addWidget(total_lbl)

root = QVBoxLayout()
root.addLayout(row1)
root.addLayout(row2)
root.addWidget(order_view)
root.addLayout(totals)
root.addWidget(clear_btn)

win.setLayout(root)
win.show()

update_display()

sys.exit(app.exec())