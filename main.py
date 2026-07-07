import sys
import numpy as np
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
from calc import FIRFilterCalculator
from plotter import FilterPlotter
from file_manager import FileManager
from ui import FIRFilterUI
class FIRFilterApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FIR Фильтр")
        self.resize(1000, 700)
        self.calculator = FIRFilterCalculator()
        self.plotter = FilterPlotter()
        self.file_manager = FileManager()
        self.ui = FIRFilterUI()
        central_widget = self.ui.create_ui()
        self.setCentralWidget(central_widget)
        self.coefficients = None
        self.filter_params = None
        self.ui.calc_button.clicked.connect(self.calculate_filter)
        self.ui.save_button.clicked.connect(self.save_coefficients)
        self.ui.type_combo.currentIndexChanged.connect(self.on_filter_type_changed)
        self.on_filter_type_changed()
    def on_filter_type_changed(self):
        self.ui.update_filter_type_ui()
    def calculate_filter(self):  
        try:
            params = self.ui.get_filter_params()
            if params['filter_type'] in ['bandpass', 'bandstop']:
                errors = self.calculator.validate_params(
                    params['filter_type'],
                    params['fs'],
                    params['f_low'],
                    params['f_high'],
                    params['numtaps']
                )
            else:
                errors = self.calculator.validate_params(
                    params['filter_type'],
                    params['fs'],
                    params['f_low'],
                    None,
                    params['numtaps']
                )
            if errors:
                self.ui.show_error("\n".join(errors))
                return
            if params['filter_type'] in ['bandpass', 'bandstop']:
                cutoff = [params['f_low'], params['f_high']]
            else:
                cutoff = params['f_low']
            if params['numtaps'] % 2 == 0:
                params['numtaps'] += 1
            self.coefficients = self.calculator.calculate_coefficients(
                filter_type=params['filter_type'],
                fs=params['fs'],
                cutoff=cutoff,
                numtaps=params['numtaps'],
                window=params['window']
            )
            frequencies, magnitude_db = self.calculator.get_frequency_response(
                self.coefficients,
                params['fs']
            )
            fig = self.plotter.create_plot(
                frequencies,
                magnitude_db,
                params['f_low'],
                params.get('f_high'),
                params['filter_type']
            )
            old_layout = self.ui.plot_container.layout()
            if old_layout:
                while old_layout.count():
                    child = old_layout.takeAt(0)
                    if child.widget():
                        child.widget().deleteLater()
            else:
                old_layout = QVBoxLayout(self.ui.plot_container)
            canvas = self.plotter.create_canvas(fig)
            old_layout.addWidget(canvas)
            self.ui.set_coefficients_text(self.coefficients)
            self.ui.enable_save_button(True)
            self.filter_params = params
            self.ui.show_info("Фильтр рассчитан успешно!") 
        except ValueError as e:
            self.ui.show_error(f"Ошибка ввода: {str(e)}")
        except Exception as e:
            self.ui.show_error(f"Неизвестная ошибка: {str(e)}")
    def save_coefficients(self):
        if self.coefficients is None:
            self.ui.show_error("Сначала рассчитайте фильтр!")
            return
        filename = self.ui.get_save_filename()
        if filename:
            try:
                params = self.filter_params or {'filter_type': 'unknown', 'window': 'unknown'}
                self.file_manager.save_coefficients(
                    filename,
                    self.coefficients,
                    params
                )
                self.ui.show_info(f"Файл сохранён: {filename}")
            except Exception as e:
                self.ui.show_error(f"Ошибка сохранения: {str(e)}")
def main():
    app = QApplication(sys.argv)
    window = FIRFilterApp()
    window.show()
    sys.exit(app.exec())
if __name__ == "__main__":
    main()