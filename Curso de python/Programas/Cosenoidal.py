import numpy as np
import matplotlib.pyplot as plt

# Parámetros de la cosenoide
frecuencia = 10  # Hz
periodo = 1 / frecuencia  # segundos
amplitud = 1
duracion = 1  # segundos

# Crear el eje de tiempo
t = np.linspace(0, duracion, 1000)
y = amplitud * np.cos(2 * np.pi * frecuencia * t)

# Graficar
plt.figure(figsize=(10, 4))
plt.plot(t, y, label='Cosenoide de 10 Hz', color='green')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.title('Onda Cosenoidal - 10 ciclos en 1 segundo')
plt.grid(True)

# Anotar el período
plt.annotate('Período = 0.1 s',
             xy=(0.1, 1), xytext=(0.1, 1.2),
             arrowprops=dict(arrowstyle='<->', color='black'),
             ha='center')

# Mostrar la frecuencia
plt.text(0.5, -1.5, 'Frecuencia = 10 Hz', ha='center', fontsize=12)

plt.ylim(-2, 2)
plt.legend()
plt.tight_layout()
plt.show()
