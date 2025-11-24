import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import Funciones


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')


# Gráficas de Plantas dentro del Invernadero
niveles = [2, 4, 6, 8]  # Alturas en el eje Y
tamaños = [1, 1.5, 2, 2.5]  # Tamaños correspondientes

for y, tamaño in zip(niveles, tamaños):
    for x in range(-2, 3):  # Rango de -2 a 2
        Funciones.Graph_Plantita(ax, x, y, tamaño)

# Graph_Invernadero(ax, ancho, largo, alto, angulo_techo)
Funciones.Graph_Invernadero(ax, 6, 10, 4, 25)
ax.set_xlabel("Ancho (m)")
ax.set_ylabel("Largo (m)")
ax.set_zlabel("Altura (m)")
ax.set_title("Estructura de Invernadero")


# Análisis de la Trayectoria Solar
# datos = [hora_inicio, hora_fin, latitud, longitud, fecha, radio esfera]

# Datos del Modelo
latitud = 19.4326  # Latitud de la Ciudad de México
longitud = -99.1332  # Longitud de CDMX
fecha = "2024-05-21" # Fecha en formato YYYY-MM_DD
datos = [6, 18, latitud, longitud, fecha, 30] #6350

  # Función que determina la posición del Sol
# Funciones.Graph_Trayectoria(datos)
Funciones.Posicion_Sol(ax, datos, 6)