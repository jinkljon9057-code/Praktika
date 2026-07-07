import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
import numpy as np
class FilterPlotter:
    def __init__(self):
        self.last_figure = None
        self.last_canvas = None
    def create_plot(self, frequencies, magnitude_db, f_low, f_high=None, filter_type="lowpass"):
        fig = Figure(figsize=(6, 4))
        ax = fig.add_subplot(111)
        ax.plot(frequencies, magnitude_db, linewidth=2, color='blue')
        ax.axvline(f_low, color='green', linestyle='--', linewidth=1.5, label=f'f_low = {f_low} Гц')
        if f_high is not None:
            ax.axvline(f_high, color='red', linestyle='--', linewidth=1.5, label=f'f_high = {f_high} Гц')
        filter_names = {
            'lowpass': 'Низкочастотный',
            'highpass': 'Высокочастотный',
            'bandpass': 'Полосовой',
            'bandstop': 'Заграждающий'
        }
        ax.set_title(f'АЧХ {filter_names.get(filter_type, filter_type)} FIR-фильтра', fontsize=12)
        ax.set_xlabel('Частота (Гц)', fontsize=10)
        ax.set_ylabel('Амплитуда (дБ)', fontsize=10)
        ax.set_ylim(-120, 5)
        ax.grid(True, alpha=0.3)
        ax.legend()
        self.last_figure = fig
        return fig   
    def create_canvas(self, fig):
        canvas = FigureCanvas(fig)
        self.last_canvas = canvas
        return canvas
    def get_last_figure(self):
        return self.last_figure
    def get_last_canvas(self):
        return self.last_canvas