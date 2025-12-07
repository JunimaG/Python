import numpy as np
import matplotlib.pyplot as plt

# Parámetros de la tangente
frecuencia = 1  # Hz (más baja para evitar demasiadas asíntotas)
periodo = 1 / frecuencia  # segundos
amplitud = 1
duracion = 2  # segundos

# Crear el eje de tiempo
t = np.linspace(-duracion/2, duracion/2, 1000)
y = amplitud * np.tan(2 * np.pi * frecuencia * t)

# Limitar valores extremos para evitar saltos infinitos
y[np.abs(y) > 10] = np.nan  # Oculta valores muy grandes

# Graficar
plt.figure(figsize=(10, 4))
plt.plot(t, y, label='Tangente de 1 Hz', color='red')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.title('Onda Tangente - con asíntotas')
plt.grid(True)

# Anotar el período
plt.annotate('Período ≈ 1 s',
             xy=(1, 0), xytext=(1, 8),
             arrowprops=dict(arrowstyle='<->', color='black'),
             ha='center')

plt.ylim(-10, 10)
plt.legend()
plt.tight_layout()
plt.show()
