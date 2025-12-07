import numpy as np
import matplotlib.pyplot as plt

# Parámetros
frecuencia =  5 # Hz
duracion = 1  # segundos
amplitud = 1

# Eje de tiempo
t = np.linspace(0, duracion, 1000)

# Señales
y_sen = amplitud * np.sin(2 * np.pi * frecuencia * t)
y_cos = amplitud * np.cos(2 * np.pi * frecuencia * t)

# Graficar
plt.figure(figsize=(10, 4))
plt.plot(t, y_sen, label='Seno (sin)', color='blue')
plt.plot(t, y_cos, label='Coseno (cos)', color='orange', linestyle='--')

# Anotaciones
plt.title('Comparación entre Seno y Coseno - 5 Hz')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
