from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QPushButton, QComboBox, QTextEdit,
    QLabel, QGroupBox, QFileDialog, QMessageBox
)
from PyQt6.QtCore import Qt
class FIRFilterUI:
    def __init__(self):
        self.fs_input = QLineEdit("1000")
        self.f_low_input = QLineEdit("100")
        self.f_high_input = QLineEdit("200")
        self.numtaps_input = QLineEdit("101")
        self.type_combo = QComboBox()
        self.type_combo.addItems([
            "lowpass", "highpass", "bandpass", "bandstop"
        ])
        self.type_display_names = {
            "lowpass": "Низкочастотный",
            "highpass": "Высокочастотный",
            "bandpass": "Полосовой",
            "bandstop": "Заграждающий"
        }
        self.window_combo = QComboBox()
        self.window_combo.addItems([
            "hamming", "hann", "blackman", "bartlett", "rectangular"
        ])
        self.calc_button = QPushButton("Рассчитать фильтр")
        self.save_button = QPushButton("Сохранить в файл")
        self.save_button.setEnabled(False)  
        self.coeff_text = QTextEdit()
        self.coeff_text.setReadOnly(True)
        self.coeff_text.setMaximumHeight(150)
        self.hint_label = QLabel(
            "Подсказки:\n"
            "• fs должна быть > 2 * f_high\n"
            "• Для полосовых фильтров укажите обе частоты\n"
            "• Больше коэффициентов = точнее фильтр"
        )
        self.hint_label.setWordWrap(True)
        self.f_high_label = QLabel("Верхняя частота (Гц):")
        self.f_high_input.setVisible(False)
        self.f_high_label.setVisible(False)
    def create_ui(self):
        main_widget = QWidget()
        main_layout = QHBoxLayout(main_widget)
        left_panel = self._create_parameters_panel()
        right_panel = self._create_results_panel()
        main_layout.addLayout(left_panel, 1)
        main_layout.addLayout(right_panel, 2)
        return main_widget
    def _create_parameters_panel(self):
        panel = QVBoxLayout()
        group = QGroupBox("Параметры фильтра")
        form = QFormLayout()
        form.addRow("Тип фильтра:", self.type_combo)
        form.addRow("Частота дискретизации (Гц):", self.fs_input)
        form.addRow("Частота среза (Гц):", self.f_low_input)
        form.addRow(self.f_high_label, self.f_high_input)
        form.addRow("Количество коэффициентов:", self.numtaps_input)
        form.addRow("Тип окна:", self.window_combo)
        group.setLayout(form)
        panel.addWidget(group)
        panel.addWidget(self.calc_button)
        panel.addWidget(self.save_button)
        panel.addWidget(self.hint_label)
        panel.addStretch()
        return panel
    def _create_results_panel(self):
        panel = QVBoxLayout()
        self.plot_container = QWidget()
        panel.addWidget(self.plot_container)
        panel.addWidget(QLabel("Коэффициенты фильтра:"))
        panel.addWidget(self.coeff_text)
        return panel
    def update_filter_type_ui(self):
        filter_type = self.type_combo.currentText()
        needs_f_high = filter_type in ['bandpass', 'bandstop']
        self.f_high_label.setVisible(needs_f_high)
        self.f_high_input.setVisible(needs_f_high)
        if needs_f_high:
            self.f_low_label_text = "Нижняя частота (Гц):"
        else:
            self.f_low_label_text = "Частота среза (Гц):"
    def get_filter_params(self):
        params = {
            'filter_type': self.type_combo.currentText(),
            'fs': float(self.fs_input.text()),
            'f_low': float(self.f_low_input.text()),
            'numtaps': int(self.numtaps_input.text()),
            'window': self.window_combo.currentText()
        }
        if params['filter_type'] in ['bandpass', 'bandstop']:
            params['f_high'] = float(self.f_high_input.text())
        return params
    def show_error(self, message):
        QMessageBox.warning(None, "Ошибка", message)
    def show_info(self, message):
        QMessageBox.information(None, "Информация", message)
    def get_save_filename(self):
        filename, _ = QFileDialog.getSaveFileName(
            None,
            "Сохранить коэффициенты",
            "fir_coefficients.txt",
            "Текстовые файлы (*.txt)"
        )
        return filename
    def set_coefficients_text(self, coefficients):
        text = "\n".join(f"{c:.10f}" for c in coefficients)
        self.coeff_text.setPlainText(text)
    def enable_save_button(self, enabled=True):
        self.save_button.setEnabled(enabled)