import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QTextEdit
)


shopping_list = []   
prices = []          

def add_item():
    name = name_input.text().strip()
    price_raw = price_input.text().strip()
    if not name:
        status.setText("Enter an item name.")
        return

    cleaned = price_raw.replace("$", "").replace(",", "")
    try:
        price = float(cleaned)
        if price < 0:
            raise ValueError
    except ValueError:
        status.setText("Price must be a non-negative number.")
        return

    shopping_list.append(name)
    prices.append(price)
    name_input.clear()
    price_input.clear()
    status.setText("")
    update_display()
    name_input.setFocus()

def calculate_total():
    return sum(prices)

def update_display():
    if shopping_list:
        lines = [f"{n} — ${p:.2f}" for n, p in zip(shopping_list, prices)]
        items_view.setPlainText("\n".join(lines))
    else:
        items_view.setPlainText("(no items yet)")
    total_lbl.setText(f"Total: ${calculate_total():.2f}")

def clear_list():
    shopping_list.clear()
    prices.clear()
    update_display()
    status.setText("Cleared.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = QWidget()
    win.setWindowTitle("Task 5 — Shopping List")
    win.resize(460, 340)

    name_input = QLineEdit();  name_input.setPlaceholderText("Item name")
    price_input = QLineEdit(); price_input.setPlaceholderText("Item price (e.g., 3.49)")

    add_btn = QPushButton("Add");   add_btn.clicked.connect(add_item)
    clear_btn = QPushButton("Clear"); clear_btn.clicked.connect(clear_list)

    items_view = QTextEdit(); items_view.setReadOnly(True)
    total_lbl = QLabel("Total: $0.00")
    status = QLabel(""); status.setStyleSheet("color:#B00020;")

    row = QHBoxLayout()
    row.addWidget(name_input); row.addWidget(price_input); row.addWidget(add_btn)

    root = QVBoxLayout()
    root.addLayout(row)
    root.addWidget(status)
    root.addWidget(items_view)
    root.addWidget(total_lbl)
    root.addWidget(clear_btn)

    win.setLayout(root)
    win.show()
    sys.exit(app.exec())
