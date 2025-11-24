import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Crear datos para la trayectoria (ejemplo: trayectoria solar)
R = 6350  # Radio
t = np.linspace(0, 2 * np.pi, 100)  # Tiempo o ángulo
x = R * np.cos(t)
y = R * np.sin(t)
z = R * np.sin(0.5 * t)  # Altura variable

# Crear figura 3D
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Graficar trayectoria completa
ax.plot(x, y, z, label='Trayectoria', color='orange')

# Añadir el punto inicial
punto, = ax.plot([], [], [], 'ro', label='Punto Móvil')

# Configurar ejes
ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_zlabel('Altura (m)')
ax.legend()

# Función de inicialización
def init():
    punto.set_data([], [])
    punto.set_3d_properties([])
    return punto,

# Función de animación
def animate(i):
    punto.set_data(x[i], y[i])            # Actualizar X e Y
    punto.set_3d_properties(z[i])         # Actualizar Z
    return punto,

# Crear animación
anim = FuncAnimation(fig, animate, init_func=init, frames=len(t), interval=50, blit=True)

# Mostrar animación
plt.show()
