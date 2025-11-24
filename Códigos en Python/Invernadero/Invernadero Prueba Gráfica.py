import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import Funciones

# Dimensiones del invernadero
ancho = 10  # metros
largo = 20  # metros
altura_pared = 3  # altura de las paredes laterales
inclinacion_techo = 30  # ángulo de inclinación del techo en grados

# Altura máxima del techo (altura de la cumbrera)
altura_techo = altura_pared + (ancho / 2) * np.tan(np.radians(inclinacion_techo))

# Crear una figura y un objeto Axes3D
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Coordenadas de los vértices
# Base del invernadero (rectángulo)
x_base = [-ancho / 2, ancho / 2, ancho / 2, -ancho / 2]
y_base = [0, 0, largo, largo]
z_base = [0, 0, 0, 0]

# Paredes laterales
x_pared = [-ancho / 2, ancho / 2, ancho / 2, -ancho / 2]
y_pared = [0, 0, largo, largo]
z_pared = [altura_pared, altura_pared, altura_pared, altura_pared]

# Cumbrera del techo (punto más alto del techo)
x_cumbrera = [0, 0]
y_cumbrera = [0, largo]
z_cumbrera = [altura_techo, altura_techo]

# Dibujar superficies de las paredes laterales
# Pared frontal
ax.plot_surface(
    np.array([x_base[0:2], x_pared[0:2]]),
    np.array([y_base[0:2], y_pared[0:2]]),
    np.array([z_base[0:2], z_pared[0:2]]),
    color='green', alpha=0.5
)

# Pared trasera
ax.plot_surface(
    np.array([x_base[2:], x_pared[2:]]),
    np.array([y_base[2:], y_pared[2:]]),
    np.array([z_base[2:], z_pared[2:]]),
    color='green', alpha=0.5
)

# Pared izquierda
ax.plot_surface(
    np.array([[x_base[0], x_base[3]], [x_pared[0], x_pared[3]]]),
    np.array([[y_base[0], y_base[3]], [y_pared[0], y_pared[3]]]),
    np.array([[z_base[0], z_base[3]], [z_pared[0], z_pared[3]]]),
    color='green', alpha=0.5
)

# Pared derecha
ax.plot_surface(
    np.array([[x_base[1], x_base[2]], [x_pared[1], x_pared[2]]]),
    np.array([[y_base[1], y_base[2]], [y_pared[1], y_pared[2]]]),
    np.array([[z_base[1], z_base[2]], [z_pared[1], z_pared[2]]]),
    color='green', alpha=0.5
)

# Dibujar superficies del techo a dos aguas
# Lado izquierdo del techo
ax.plot_surface(
    np.array([[-ancho / 2, 0], [-ancho / 2, 0]]),
    np.array([[0, 0], [largo, largo]]),
    np.array([[altura_pared, altura_techo], [altura_pared, altura_techo]]),
    color='red', alpha=0.5
)

# Lado derecho del techo
ax.plot_surface(
    np.array([[ancho / 2, 0], [ancho / 2, 0]]),
    np.array([[0, 0], [largo, largo]]),
    np.array([[altura_pared, altura_techo], [altura_pared, altura_techo]]),
    color='red', alpha=0.5
)

# Agregar el rectángulo pequeño sobre el techo
# Definir el rectángulo pequeño en el techo (por ejemplo, de 3x5 metros)
rect_x = [-3, 3, 3, -3]  # Coordenadas X del rectángulo
rect_y = [10, 10, 15, 15]  # Coordenadas Y del rectángulo (dentro de la longitud del techo)
rect_z = [altura_techo, altura_techo, 5, 5]  # Altura igual a la cumbrera del techo

# Dibujar el rectángulo pequeño
ax.plot_trisurf(
    np.array(rect_x),
    np.array(rect_y),
    np.array(rect_z),
    color='blue', alpha=0.6, linewidth=0.5
)

# Añadir líneas punteadas en los vértices
# Base
for i in range(4):
    ax.plot(
        [x_base[i], x_base[(i+1) % 4]],
        [y_base[i], y_base[(i+1) % 4]],
        [z_base[i], z_base[(i+1) % 4]],
        'b--', linewidth=1
    )

# Aristas verticales
for i in range(4):
    ax.plot(
        [x_base[i], x_pared[i]],
        [y_base[i], y_pared[i]],
        [z_base[i], z_pared[i]],
        'b--', linewidth=1
    )

# Cumbrera del techo
ax.plot(x_cumbrera, y_cumbrera, z_cumbrera, 'b--', linewidth=1)

# Borde del techo
for i in range(2):
    ax.plot(
        [x_pared[i], x_cumbrera[0]],
        [y_pared[i], y_cumbrera[0]],
        [z_pared[i], z_cumbrera[0]],
        'b--', linewidth=1
    )
    ax.plot(
        [x_pared[i+2], x_cumbrera[1]],
        [y_pared[i+2], y_cumbrera[1]],
        [z_pared[i+2], z_cumbrera[1]],
        'b--', linewidth=1
    )

Funciones.Graph_Plantita(ax, 2, 3, 2.5)


# Ajustes de la gráfica
ax.set_xlabel("Ancho (m)")
ax.set_ylabel("Largo (m)")
ax.set_zlabel("Altura (m)")
ax.set_title("Estructura de un Invernadero con Rectángulo sobre el Techo")
plt.show()





