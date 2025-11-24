#   CÓDIGO DE FUNCIONES DE CÁLCULO Y ANÁLISIS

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


