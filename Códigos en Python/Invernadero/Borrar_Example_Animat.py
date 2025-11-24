# Ejemplo de Animacion

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Crear la figura y los ejes 3D
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Configurar los límites del gráfico
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_zlim(0, 10)

# Etiquetas
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Inicializar el punto
punto, = ax.plot([], [], [], 'ro', label="Movimiento")  # 'ro' es un punto rojo
ax.legend()

# Datos para el movimiento
t = np.linspace(0, 2*np.pi, 100)  # Tiempo simulado
x = np.cos(t) * 5                # Movimiento circular en X
y = np.sin(t) * 5                # Movimiento circular en Y
z = t                            # Movimiento lineal en Z

# Función de inicialización
def init():
    punto.set_data([], [])
    punto.set_3d_properties([])
    return punto,

# Función de animación
def animate(hora):
    # Actualizar las coordenadas del punto en función de "hora"
    punto.set_data(x[hora], y[hora])
    punto.set_3d_properties(z[hora])
    return punto,

# Crear la animación
ani = FuncAnimation(fig, animate, init_func=init, frames=len(t), interval=50, blit=True)

plt.show()
