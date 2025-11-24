#   CÓDIGO DE FUNCIONES DE CÁLCULO Y ANÁLISIS COPIA DE SEGURIDAD FUNCIONES

import cv2 
import numpy as np
import math
import matplotlib.pyplot as plt
import numpy as np
import openpyxl

# Función del paraboloide
def Paraboloide(a,b,c):
    return (a**2 + b**2) / c

# Función de rotación de img
def rotate_image(image, angle):
    # Obtener las dimensiones de la imagen
    (h, w) = image.shape[:2]
    
    # Calcular el centro de la imagen
    center = (w / 2, h / 2)
    
    # Crear la matriz de rotación
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    
    # Rotar la imagen
    rotated_image = cv2.warpAffine(image, M, (w, h))
    
    return rotated_image

# Función para eliminar bordes de la imagen
def cut_img(imagen_matriz):
    
    # Convertir la matriz a imagen (si no está ya en formato adecuado)
    if len(imagen_matriz.shape) == 2:
        gris = imagen_matriz  # La imagen ya está en escala de grises
    else:
        gris = cv2.cvtColor(imagen_matriz, cv2.COLOR_BGR2GRAY)                            

    # Aplicar un umbral para binarizar la imagen
    _, umbral = cv2.threshold(gris, 240, 255, cv2.THRESH_BINARY_INV)

    # Encontrar los contornos
    contornos, _ = cv2.findContours(umbral, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Encontrar el contorno más grande
    contorno = max(contornos, key=cv2.contourArea)

    # Encontrar el bounding box del contorno
    x, y, w, h = cv2.boundingRect(contorno)

    # Recortar la imagen
    imagen_recortada = gris[y:y+h, x:x+w]
    
    # Convertir la imagen recortada a una matriz
    matriz = np.array(imagen_recortada)

    return matriz

# Función para calcular el área de la hoja
def get_area(matriz, l):
    contador = np.sum(matriz == 1)
    (h, w) = matriz.shape[:2]
    area = contador * l*l / (h * w) 
    return area


def EcuacionCuadratica(a, b, c):
    # Calcula el discriminante
    discriminant = b**2 - 4*a*c
    
    # Si el discriminante es positivo, hay dos soluciones reales<
    if discriminant > 0:
        t1 = (-b + math.sqrt(discriminant)) / (2*a)
        t2 = (-b - math.sqrt(discriminant)) / (2*a)
        t = min(t1, t2)
        return t
    
    # Si el discriminante es igual a cero, hay una solución real (doble)
    elif discriminant == 0:
        t = -b / (2*a)
        return t
    
    # Si el discriminante es negativo, las soluciones son complejas
    else:
        return 0
    

def heatmap(data, row_labels, col_labels, ax = None,
            cbar_kw = {}, cbarlabel = "", **kwargs):

    if not ax:
      ax = plt.gca()

    im = ax.imshow(data, **kwargs)

    cbar = ax.figure.colorbar(im, ax = ax, **cbar_kw)
    cbar.ax.set_ylabel(cbarlabel, rotation = -90, va = "bottom")

    ax.set_xticks(np.arange(data.shape[1]), labels = col_labels)
    ax.set_yticks(np.arange(data.shape[0]), labels = row_labels)

    ax.tick_params(top = True, bottom = False,
                   labeltop = True, labelbottom = False)

    plt.setp(ax.get_xticklabels(), rotation = -30, ha = "right",
             rotation_mode = "anchor")

    ax.spines[:].set_visible(False)

    ax.set_xticks(np.arange(data.shape[1] + 1) - 0.5, minor = True)
    ax.set_yticks(np.arange(data.shape[0] + 1) - 0.5, minor = True)
    ax.grid(which = "minor", color = "w", linestyle = '-', linewidth = 0)
    ax.tick_params(which =  "minor", bottom = False, left = False)

    return im, cbar


def annotate_heatmap(im, data = None, valfmt="{x:.2f}",
                     textcolors = ("black", "white"),
                     threshold = None, **textkw):

    if not isinstance(data, (list, np.ndarray)):
        data = im.get_array()

    if threshold is not None:
        threshold = im.norm(threshold)
    else:
        threshold = im.norm(data.max())/2.

    kw = dict(horizontalalignment = "center",
              verticalalignment = "center")
    kw.update(textkw)

    if isinstance(valfmt, str):
        valfmt = matplotlib.ticker.StrMethodFormatter(valfmt)

    texts = []
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            kw.update(color=textcolors[int(im.norm(data[i, j]) > threshold)])
            text = im.axes.text(j, i, valfmt(data[i, j], None), **kw)
            texts.append(text)

    return texts


def Suma_Columna(Nombre_archivo, columna):

    # Carga el archivo de Excel
    archivo = Nombre_archivo
    wb = openpyxl.load_workbook(archivo)
    
    # Selecciona la hoja activa o especifica una hoja
    hoja = wb.active  # o wb['nombre_de_la_hoja']
    
    # Especifica la columna que quieres sumar (por ejemplo, la columna 'B')
    # columna = 'H'
    
    # Inicializa la suma
    suma = 0
    
    # Itera por las celdas de la columna desde la segunda fila (para evitar la cabecera)
    for celda in hoja[columna][1:]:  # [1:] omite la primera fila
        if isinstance(celda.value, (int, float)):  # Asegúrate de que es un número
            suma += celda.value
    
    return suma



def Graph_Plantita(x, y):
    
    # Crear la figura y el eje 3D
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Variables de posición
    x_offset = 2  # Posición en X
    y_offset = 3  # Posición en Y

    # Tallo
    tallo_z = np.linspace(0, 6, 100)
    tallo_x = np.zeros_like(tallo_z) + x_offset
    tallo_y = np.zeros_like(tallo_z) + y_offset
    ax.plot(tallo_x, tallo_y, tallo_z, color='green', linewidth=3)

    # Hojas
    # Hoja izquierda
    theta = np.linspace(0, np.pi, 100)
    hoja_izquierda_x = -np.sin(theta) + x_offset
    hoja_izquierda_y = np.cos(theta) + y_offset
    hoja_izquierda_z = 3 + 0.5 * np.sin(2 * theta)
    ax.plot(hoja_izquierda_x, hoja_izquierda_y, hoja_izquierda_z, color='limegreen', linewidth=2)

    # Hoja derecha
    hoja_derecha_x = np.sin(theta) + x_offset
    hoja_derecha_y = np.cos(theta) + y_offset
    hoja_derecha_z = 4 + 0.5 * np.sin(2 * theta)
    ax.plot(hoja_derecha_x, hoja_derecha_y, hoja_derecha_z, color='limegreen', linewidth=2)

    # Flor
    phi = np.linspace(0, 2 * np.pi, 100)
    flor_x = 0.5 * np.cos(phi) + x_offset
    flor_y = 0.5 * np.sin(phi) + y_offset
    flor_z = np.full_like(flor_x, 6.5)
    ax.plot_surface(
        flor_x[:, None], flor_y[:, None], flor_z[:, None],
        color='red', alpha=0.8
    )

    # Centro de la flor
    centro_x = 0.2 * np.cos(phi) + x_offset
    centro_y = 0.2 * np.sin(phi) + y_offset
    centro_z = np.full_like(centro_x, 6.7)
    ax.plot_surface(
        centro_x[:, None], centro_y[:, None], centro_z[:, None],
        color='yellow', alpha=0.9
    )

    # Ajustar los límites de los ejes
    ax.set_xlim(-2, 6)
    ax.set_ylim(-2, 6)
    ax.set_zlim(0, 8)

    # Etiquetas y vista
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("Plantita en 3D con posición ajustable 🌱")
    ax.view_init(elev=20, azim=30)

    # Mostrar la gráfica
    plt.show()


def Graph_Invernadero(ax, ancho, largo, alto, angulo_techo):
    
    # Dimensiones del invernadero
    ancho = ancho  # metros
    largo = largo  # metros
    altura_pared = alto  # altura de las paredes laterales
    inclinacion_techo = angulo_techo  # ángulo de inclinación del techo en grados
    
    # Altura máxima del techo (altura de la cumbrera)
    altura_techo = altura_pared + (ancho / 2) * np.tan(np.radians(inclinacion_techo))
    
    # Crear una figura y un objeto Axes3D
    # fig = plt.figure()
    # ax = fig.add_subplot(111, projection='3d')
    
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
        color='blue', alpha=0.3
    )
    
    # Pared trasera
    ax.plot_surface(
        np.array([x_base[2:], x_pared[2:]]),
        np.array([y_base[2:], y_pared[2:]]),
        np.array([z_base[2:], z_pared[2:]]),
        color='blue', alpha=0.3
    )
    
    # Pared izquierda
    ax.plot_surface(
        np.array([[x_base[0], x_base[3]], [x_pared[0], x_pared[3]]]),
        np.array([[y_base[0], y_base[3]], [y_pared[0], y_pared[3]]]),
        np.array([[z_base[0], z_base[3]], [z_pared[0], z_pared[3]]]),
        color='blue', alpha=0.3
    )
    
    # Pared derecha
    ax.plot_surface(
        np.array([[x_base[1], x_base[2]], [x_pared[1], x_pared[2]]]),
        np.array([[y_base[1], y_base[2]], [y_pared[1], y_pared[2]]]),
        np.array([[z_base[1], z_base[2]], [z_pared[1], z_pared[2]]]),
        color='blue', alpha=0.3
    )
    
    # Dibujar superficies del techo a dos aguas
    # Lado izquierdo del techo
    ax.plot_surface(
        np.array([[-ancho / 2, 0], [-ancho / 2, 0]]),
        np.array([[0, 0], [largo, largo]]),
        np.array([[altura_pared, altura_techo], [altura_pared, altura_techo]]),
        color='red', alpha=0.4
    )
    
    # Lado derecho del techo
    ax.plot_surface(
        np.array([[ancho / 2, 0], [ancho / 2, 0]]),
        np.array([[0, 0], [largo, largo]]),
        np.array([[altura_pared, altura_techo], [altura_pared, altura_techo]]),
        color='red', alpha=0.4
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
    
    # Ajustes de la gráfica
    ax.set_xlabel("Ancho (m)")
    ax.set_ylabel("Largo (m)")
    ax.set_zlabel("Altura (m)")
    ax.set_title("Estructura de Invernadero")
    plt.show()
