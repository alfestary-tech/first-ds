import sqlite3
import sys
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem


BASE_DIR = Path(__file__).parent


class CoffeeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE_DIR / "main.ui"), self)
        self.load_coffee()

    def load_coffee(self):
        with sqlite3.connect(BASE_DIR / "coffee.sqlite") as connection:
            rows = connection.execute(
                "SELECT id, name, roast, form, taste, price, package_grams "
                "FROM coffee ORDER BY id"
            ).fetchall()

        self.tableWidget.setRowCount(len(rows))
        for row_number, row in enumerate(rows):
            for column_number, value in enumerate(row):
                self.tableWidget.setItem(
                    row_number, column_number, QTableWidgetItem(str(value))
                )
        self.tableWidget.resizeColumnsToContents()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CoffeeWindow()
    window.show()
    sys.exit(app.exec())
