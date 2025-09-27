import numpy as np
from scipy.signal import butter, filtfilt
import matplotlib.pyplot as plt
import wfdb

# Bandpass filter helper
def bandpass_filter(signal, lowcut, highcut, fs, order=4):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    y = filtfilt(b, a, signal)
    return y

# Load a record (same as before)
record = wfdb.rdrecord('../data/raw/mitdb/100')
fs = record.fs
signal = record.p_signal[:, 0]

# Filter the signal
filtered = bandpass_filter(signal, 0.5, 40, fs)

# Show original and filtered together
plt.figure(figsize=(12,4))
plt.plot(signal, label='Raw')
plt.plot(filtered, label='Filtered (0.5-40 Hz)', alpha=0.8)
plt.legend()
plt.title('Raw vs. Filtered ECG')
plt.xlabel('Sample')
plt.ylabel('Amplitude')
plt.show()