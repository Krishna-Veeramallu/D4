import wfdb
import matplotlib.pyplot as plt

# Load the first downloaded record (100)
record = wfdb.rdrecord('data/raw/mitdb/100')

# Plot the first ECG channel
plt.plot(record.p_signal[:, 0])
plt.title("MIT-BIH ECG Record 100 - Channel 1")
plt.xlabel("Sample Number")
plt.ylabel("Amplitude")
plt.show()