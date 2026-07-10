import sys
from PyQt6.QtWidgets import QApplication
from app import FIRFilterApp

app = QApplication(sys.argv)
window = FIRFilterApp()
window.show()
sys.exit(app.exec())