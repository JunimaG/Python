import numpy as np
import matplotlib.pyplot as plt

f = np.linspace(1, 1000, 1000)
L = 0.45
C = 100e-6
R = 10

XL = 2 * np.pi * f * L
XC = 1 / (2 * np.pi * f * C)

plt.plot(f, XL, label='X_L (Inductiva)')
plt.plot(f, XC, label='X_C (Capacitiva)')
plt.axhline(R, color='gray', linestyle='--', label='R (Resistencia)')
plt.axvline(23.7, color='red', linestyle=':', label='f₀ (Resonancia)')

plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Reactancia (Ω)')
plt.title('Reactancias y resistencia vs frecuencia')
plt.legend()
plt.grid(True)
plt.show()
