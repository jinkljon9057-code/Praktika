import sys
from PyQt6.QtWidgets import QApplication
from app import FIRFilterApp

if __name__ == "__main__":
 app = QApplication(sys.argv)
 window = FIRFilterApp()
 window.show()
 sys.exit(app.exec())