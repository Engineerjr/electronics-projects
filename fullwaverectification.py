import numpy as np
import matplotlib.pyplot as plt

# Parameters
Vm = 10          # Peak voltage (V)
f = 50           # Frequency (Hz)
t = np.linspace(0, 0.1, 1000)  # Time (0 to 0.1 seconds)

# Original AC sine wave
Vin = Vm * np.sin(2 * np.pi * f * t)

# Full-wave rectified output
Vout = np.abs(Vin)

# Plot
plt.figure(figsize=(10, 5))

plt.plot(t, Vin, label='Input AC Signal', linestyle='--')
plt.plot(t, Vout, label='Full-Wave Rectified Output', linewidth=2)

plt.title('Full-Wave Rectification')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()