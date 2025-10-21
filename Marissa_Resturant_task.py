import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QTextEdit
)
from PySide6.QtCore import Qt


class RestaurantPOS(QWidget):
    TAX_RATE = 0.06  # 6%

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Quick-Serve Order")

        self.current_order = []
        self.menu = {
            "Burger": 8.99,
            "Pizza": 12.99,
            "Salad": 6.50,
            "Fries": 3.50,
            "Drink": 2.99
        }

        self._build_ui()
        self.update_display()

    def add_to_order(self, item: str, price: float):
        """Add item to current order."""
        self.current_order.append((item, float(price)))
        self.update_display()

    def calculate_subtotal(self) -> float:
        """Return sum of all prices in current_order."""
        return sum(price for _, price in self.current_order)

    def calculate_tax(self, subtotal: float) -> float:
        """Return tax amount based on TAX_RATE."""
        return subtotal * self.TAX_RATE

    def calculate_total(self) -> float:
        """Return final total (subtotal + tax)."""
        subtotal = self.calculate_subtotal()
        return subtotal + self.calculate_tax(subtotal)

    def clear_order(self):
        """Clear the order and update display."""
        if self.current_order:
            self.current_order.clear()
            self.update_display()

    def update_display(self):
        """Update all UI elements with current order info."""
        if not self.current_order:
            self.order_text.setPlainText("No items yet...")
        else:
            lines = [f"{item} — ${price:.2f}" for item, price in self.current_order]
            self.order_text.setPlainText("\n".join(lines))

        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax(subtotal)
        total = self.calculate_total()

        self.subtotal_lbl.setText(f"Subtotal: ${subtotal:.2f}")
        self.tax_lbl.setText(f"Tax (6%): ${tax:.2f}")
        self.total_lbl.setText(f"Total: ${total:.2f}")

    def _build_ui(self):
        def make_menu_button(name: str) -> QPushButton:
            btn = QPushButton(f"{name} (${self.menu[name]:.2f})")
            btn.clicked.connect(lambda: self.add_to_order(name, self.menu[name]))
            return btn

        burger_btn = make_menu_button("Burger")
        pizza_btn  = make_menu_button("Pizza")
        salad_btn  = make_menu_button("Salad")
        fries_btn  = make_menu_button("Fries")
        drink_btn  = make_menu_button("Drink")

        row1 = QHBoxLayout()
        row1.addWidget(burger_btn)
        row1.addWidget(pizza_btn)

        row2 = QHBoxLayout()
        row2.addWidget(salad_btn)
        row2.addWidget(fries_btn)
        row2.addWidget(drink_btn)


        self.order_text = QTextEdit()
        self.order_text.setReadOnly(True)
        self.order_text.setPlaceholderText("No items yet...")

        self.subtotal_lbl = QLabel("Subtotal: $0.00")
        self.tax_lbl = QLabel("Tax (6%): $0.00")
        self.total_lbl = QLabel("Total: $0.00")
        for lbl in (self.subtotal_lbl, self.tax_lbl, self.total_lbl):
            lbl.setAlignment(Qt.AlignRight)


        clear_btn = QPushButton("Clear Order")
        clear_btn.clicked.connect(self.clear_order)

 
        main = QVBoxLayout()
        main.addLayout(row1)
        main.addLayout(row2)
        main.addWidget(self.order_text)
        main.addWidget(self.subtotal_lbl)
        main.addWidget(self.tax_lbl)
        main.addWidget(self.total_lbl)
        main.addWidget(clear_btn)

        self.setLayout(main)
        self.resize(480, 420)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RestaurantPOS()
    window.show()
    sys.exit(app.exec())
