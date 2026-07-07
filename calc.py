import numpy as np
from scipy import signal
class FIRFilterCalculator:
    def __init__(self):
        self.pass_zero_map = {
            "lowpass": True,
            "highpass": False,
            "bandpass": False,
            "bandstop": True
        }
        self.last_coefficients = None
        self.last_params = None
    def calculate_coefficients(self, filter_type, fs, cutoff, numtaps, window):
        pass_zero = self.pass_zero_map.get(filter_type, True)
        coefficients = signal.firwin(
            numtaps=numtaps,
            cutoff=cutoff,
            window=window,
            pass_zero=pass_zero,
            fs=fs
        )
        self.last_coefficients = coefficients
        self.last_params = {
            'filter_type': filter_type,
            'fs': fs,
            'cutoff': cutoff,
            'numtaps': numtaps,
            'window': window
        }
        return coefficients
    def get_frequency_response(self, coefficients, fs, num_points=2048):
        w, h = signal.freqz(coefficients, worN=num_points, fs=fs)
        magnitude_db = 20 * np.log10(np.abs(h) + 1e-12)
        return w, magnitude_db
    def validate_params(self, filter_type, fs, f_low, f_high=None, numtaps=101):
        errors = []
        if fs <= 0:
            errors.append("Частота дискретизации должна быть больше 0")
        if f_low <= 0:
            errors.append("Частота среза должна быть больше 0")
        if filter_type in ['bandpass', 'bandstop']:
            if f_high is None:
                errors.append("Для полосового фильтра нужна f_high")
            elif f_high <= f_low:
                errors.append("f_high должна быть больше f_low")
            elif f_high >= fs / 2:
                errors.append("f_high должна быть меньше fs/2")
        if numtaps < 3:
            errors.append("Нужно минимум 3 коэффициента")
        if filter_type in ['lowpass', 'highpass']:
            if f_low >= fs / 2:
                errors.append("f_low должна быть меньше fs/2")
        return errors
    def get_last_coefficients(self):
        return self.last_coefficients
    def get_last_params(self):
        return self.last_params