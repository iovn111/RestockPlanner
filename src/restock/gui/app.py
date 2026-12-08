"""Start the RestockPlanner desktop application."""

import sys

from PySide6.QtWidgets import QApplication, QMainWindow


def create_window() -> QMainWindow:
    window = QMainWindow()
    window.setWindowTitle("RestockPlanner")
    window.resize(800, 520)
    return window


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("RestockPlanner")

    window = create_window()
    window.show()
    return app.exec()
