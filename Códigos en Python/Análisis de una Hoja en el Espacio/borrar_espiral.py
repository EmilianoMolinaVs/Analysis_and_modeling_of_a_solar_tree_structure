import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Parámetros de la espiral
h = 6
n = 30
R0 = 0.8
k = R0 / (2 * n * np.pi)
c = h / (2 * n * np.pi)
t = np.linspace(0, 2 * n * np.pi, 1000)  # 10 espirales

# Ecuaciones paramétricas
x = (R0 - k * t) * np.cos(t)
y = (R0 - k * t) * np.sin(t)
z = c * t

# Graficar la espiral
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(x, y, z)

# Establecer los límites en los ejes
ax.set_xlim([-4, 4])
ax.set_ylim([-4, 4])
ax.set_zlim([0, 6])

# Añadir títulos a los ejes
ax.set_title("Espiral Ascendente con Radio Decreciente y Alta Pendiente")
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.set_zlabel('Eje Z')

plt.show()
