import numpy as np
class FileManager:
    def __init__(self):
        self.last_filename = None
        self.last_data = None
    def save_coefficients(self, filename, coefficients, params):
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# Коэффициенты FIR-фильтра\n")
            f.write(f"# Тип: {params.get('filter_type', 'unknown')}\n")
            f.write(f"# Частота дискретизации: {params.get('fs', '?')} Гц\n")
            f.write(f"# Частота среза: {params.get('f_low', '?')} Гц\n")
            if 'f_high' in params:
                f.write(f"# Верхняя частота: {params.get('f_high', '?')} Гц\n")
            f.write(f"# Количество коэффициентов: {len(coefficients)}\n")
            f.write(f"# Тип окна: {params.get('window', '?')}\n")
            f.write("#" + "="*50 + "\n")
            for c in coefficients:
                f.write(f"{c:.10f}\n")
        self.last_filename = filename
        self.last_data = coefficients
        return True
    def load_coefficients(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()  
        coefficients = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                try:
                    coefficients.append(float(line))
                except ValueError:
                    continue
        self.last_filename = filename
        self.last_data = np.array(coefficients)
        return np.array(coefficients)
    def get_last_filename(self):
        return self.last_filename
    def get_last_data(self):
        return self.last_data