#   CÓDIGO DE FUNCIONES DE CÁLCULO Y ANÁLISIS

import cv2 
import numpy as np
import math
import matplotlib.pyplot as plt
import openpyxl
from math import radians, degrees, sin, cos, asin, atan2, tan
from datetime import datetime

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


def Graph_Plantita(ax, x_offset, y_offset, altura):
    
    # Tallo
    tallo_z = np.linspace(0, altura, 100)
    tallo_x = np.zeros_like(tallo_z) + x_offset
    tallo_y = np.zeros_like(tallo_z) + y_offset
    ax.plot(tallo_x, tallo_y, tallo_z, color='green', linewidth=3)

    # Hojas (escala proporcional a la altura)
    theta = np.linspace(0, np.pi, 100)
    hoja_amplitud = 0.2 * altura  # Proporcional al 20% de la altura
    hoja_desplazamiento = altura / 2  # Ubicadas a la mitad de la altura
    # Hoja izquierda
    hoja_izquierda_x = -hoja_amplitud * np.sin(theta) + x_offset
    hoja_izquierda_y = hoja_amplitud * np.cos(theta) + y_offset
    hoja_izquierda_z = hoja_desplazamiento + 0.1 * altura * np.sin(2 * theta)
    ax.plot(hoja_izquierda_x, hoja_izquierda_y, hoja_izquierda_z, color='limegreen', linewidth=2)
    # Hoja derecha
    hoja_derecha_x = hoja_amplitud * np.sin(theta) + x_offset
    hoja_derecha_y = hoja_amplitud * np.cos(theta) + y_offset
    hoja_derecha_z = hoja_desplazamiento + 0.1 * altura * np.sin(2 * theta)
    ax.plot(hoja_derecha_x, hoja_derecha_y, hoja_derecha_z, color='limegreen', linewidth=2)

    # Flor (proporcional a la altura)
    phi = np.linspace(0, 2 * np.pi, 100)
    flor_radio = 0.1 * altura  # Tamaño de la flor proporcional a la altura
    flor_x = flor_radio * np.cos(phi) + x_offset
    flor_y = flor_radio * np.sin(phi) + y_offset
    flor_z = np.full_like(flor_x, altura + 0.1 * altura)
    ax.plot_surface(
        flor_x[:, None], flor_y[:, None], flor_z[:, None],
        color='red', alpha=0.8
    )

    # Centro de la flor
    centro_radio = 0.05 * altura  # Tamaño del centro de la flor proporcional
    centro_x = centro_radio * np.cos(phi) + x_offset
    centro_y = centro_radio * np.sin(phi) + y_offset
    centro_z = np.full_like(centro_x, altura + 0.2 * altura)
    ax.plot_surface(
        centro_x[:, None], centro_y[:, None], centro_z[:, None],
        color='yellow', alpha=0.9
    )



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
    # ax.set_xlabel("Ancho (m)")
    # ax.set_ylabel("Largo (m)")
    # ax.set_zlabel("Altura (m)")
    # ax.set_title("Estructura de Invernadero")
    plt.show()


# Funciones de Trayectoria del Sol

def fecha_to_dia(fecha):
    fecha = datetime.strptime(fecha, '%Y-%m-%d')  # Convierte la cadena a fecha
    dia_del_anio = fecha.timetuple().tm_yday     # Obtiene el día del año
    # print(f"El día del año para {fecha} es: {dia_del_anio}")
    return dia_del_anio


def declinacion_solar(dia):
    # Constantes
    inclinacion = 23.45  # Inclinación axial en grados
    dias_anio = 365      # Días en un año
    dia_referencia = 81  # Día aproximado del equinoccio de primavera (21 de marzo)

    # Fórmula de declinación solar
    declination = inclinacion * math.sin(math.radians((360 / dias_anio) * (dia - dia_referencia)))
    return declination


# Función para calcular altitud solar
def calculate_altitude(lat, delta, H):
    lat = radians(lat)
    delta = radians(delta)
    H = radians(H)
    return degrees(asin(sin(lat) * sin(delta) + cos(lat) * cos(delta) * cos(H)))

# Función para calcular acimut solar
def calculate_azimuth(lat, delta, H):
    lat = radians(lat)
    delta = radians(delta)
    H = radians(H)
    numerator = sin(H)
    denominator = cos(H) * sin(lat) - tan(delta) * cos(lat)
    azimuth = atan2(numerator, denominator)
    azimuth_deg = (degrees(azimuth) + 360) % 360  # Ajuste al rango [0, 360]
    return azimuth_deg


def potencia_solar(theta_z, I0=1367, k=0.14):
    """
    Calcula la potencia solar en la superficie terrestre en función del ángulo cenital.
    
    Parámetros:
        theta_z (float): Ángulo cenital en grados.
        I0 (float): Irradiancia solar extraterrestre (W/m²), por defecto 1367 W/m².
        k (float): Coeficiente de atenuación atmosférica, por defecto 0.14.

    Retorna:
        float: Potencia solar en la superficie terrestre (W/m²).
    """
    if theta_z >= 90:
        return 0  # Sol por debajo del horizonte, no hay irradiancia
    AM = 1 / np.cos(np.radians(theta_z))  # Masa de aire
    I = I0 * np.exp(-k * AM)  # Atenuación atmosférica
    return I




def Graph_Trayectoria(datos):
    
    # Datos del Modelo
    inicio = datos[0]
    fin = datos[1]
    latitud = datos[2]
    longitud = datos[3]
    fecha = datos[4]
    R = datos[5]
    
    # Calcula el día del año correpondiente a la fecha
    dia = fecha_to_dia(fecha)
    declination = declinacion_solar(dia)
    
    # Generar datos para el día completo
    hours = np.linspace(inicio, fin, 100)  # De 0 a 24 horas
    altitudes = []
    azimuths = []
    
    for hour in hours:
        H = 15 * (hour - 12)  # Ángulo horario en grados
        altitude = calculate_altitude(latitud, declination, H)
        azimuth = calculate_azimuth(latitud, declination, H)
        altitudes.append(altitude)
        azimuths.append(azimuth)
    
    # Convertir a coordenadas cartesianas para la gráfica 3D
    x = []
    y = []
    z = []
    
    for i in range(len(altitudes)):
        alt = radians(altitudes[i])
        az = radians(azimuths[i])
        x.append(R * cos(alt) * sin(az))  # Proyección en X
        y.append(R * cos(alt) * cos(az))  # Proyección en Y
        z.append(R * sin(alt))  # Altitud
    
    # Crear gráfica 3D
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    
    # Graficar la trayectoria solar
    ax.plot(x, y, z, label="Trayectoria Solar", color="orange")
    
    # Añadir el punto sobre el que se mide el ángulo (observador)
    ax.scatter(0, 0, 0, color='red', s=100, label='Observador')
    
    # Configuración de etiquetas
    ax.set_xlabel("X (Km) - Este")
    ax.set_ylabel("Y (Km) - Norte")
    ax.set_zlabel("Altitud (Km)")
    ax.set_title("Trayectoria Solar - CDMX (Km)")
    ax.legend()
    
    plt.show()


def Posicion_Sol(ax, datos, hora):
    
    # Datos del Modelo
    inicio = datos[0]
    fin = datos[1]
    latitud = datos[2]
    longitud = datos[3]
    fecha = datos[4]
    R = datos[5]
    
    # Calcula el día del año correpondiente a la fecha
    dia = fecha_to_dia(fecha)
    declination = declinacion_solar(dia)
    
    # Generar datos para el día completo
    hours = np.linspace(inicio, fin, 100)  # De 0 a 24 horas
    altitudes = []
    azimuths = []
    
    for hour in hours:
        H = 15 * (hour - 12)  # Ángulo horario en grados
        altitude = calculate_altitude(latitud, declination, H)
        azimuth = calculate_azimuth(latitud, declination, H)
        altitudes.append(altitude)
        azimuths.append(azimuth)
        
    h = 15 * (hora - 12)  # Ángulo horario en grados
    Alt_deseada = radians(calculate_altitude(latitud, declination, h))
    Azi_deseada = radians(calculate_azimuth(latitud, declination, h))
    x_Sol = round((R * cos(Alt_deseada) * sin(Azi_deseada)), 3)  # Proyección en X
    y_Sol = round((R * cos(Alt_deseada) * cos(Azi_deseada)), 3)  # Proyección en Y
    z_Sol = round((R * sin(Alt_deseada)), 3)  # Altitud
    
    # Convertir a coordenadas cartesianas para la gráfica 3D
    x = []
    y = []
    z = []
    
    for i in range(len(altitudes)):
        alt = radians(altitudes[i])
        az = radians(azimuths[i])
        x.append(R * cos(alt) * sin(az))  # Proyección en X
        y.append(R * cos(alt) * cos(az))  # Proyección en Y
        z.append(R * sin(alt))  # Altitud
    
    # Crear gráfica 3D
    # fig = plt.figure(figsize=(10, 7))
    # ax = fig.add_subplot(111, projection='3d')
    
    # Graficar la trayectoria solar
    ax.plot(x, y, z, label="Trayectoria Solar", color="orange")
    
    # Añadir el punto sobre el que se mide el ángulo (observador)
    ax.scatter(0, 0, 0, color='blue', s=100, label='Observador')
    
    # Añadir la posición deseada por el usuario
    ax.scatter(x_Sol, y_Sol, z_Sol, color='red', s=100, label='Posición')
    print(f"La posición actual del Sol es: {x_Sol, y_Sol, z_Sol}")
    
    # ax.set_box_aspect([1, 1, 1])  # Mantener proporciones
    # ax.grid(False)  # Desactiva la cuadrícula
    # ax.w_xaxis.line.set_color((1.0, 1.0, 1.0, 0.0))  # Eje X invisible
    # ax.w_yaxis.line.set_color((1.0, 1.0, 1.0, 0.0))  # Eje Y invisible
    # ax.w_zaxis.line.set_color((1.0, 1.0, 1.0, 0.0))  # Eje Z invisible
    
    # # Mostrar líneas en los ejes
    # ax.xaxis.pane.fill = False  # Sin relleno en el plano XY
    # ax.yaxis.pane.fill = False  # Sin relleno en el plano YZ
    # ax.zaxis.pane.fill = False  # Sin relleno en el plano ZX
    
    # # Establecer color y grosor para los ejes
    # ax.xaxis.line.set_color('black')
    # ax.yaxis.line.set_color('black')
    # ax.zaxis.line.set_color('black')

    # ax.patch.set_alpha(0)  # Fondo transparente
    # ax.view_init(elev=20, azim=45)  # Ángulo de vista personalizado
    # ax.dist = 10  # Ajusta la distancia de la vista
    
    ax.set_xlim([-20, 20])  # Límite en X
    ax.set_ylim([-20, 20]) # Límite en Y
    ax.set_zlim([0, 40])  # Límite en Z

    # ax.quiver(0, 0, 0, 1, 0, 0, color='red')   # Eje X
    # ax.quiver(0, 0, 0, 0, 1, 0, color='green') # Eje Y
    # ax.quiver(0, 0, 0, 0, 0, 1, color='blue')  # Eje Z


    
    # Configuración de etiquetas
    ax.set_xlabel("Oeste <- -> Este")
    ax.set_ylabel("(-) Norte | (+) Sur")
    ax.set_zlabel("Altitud (Km)")
    ax.set_title("Trayectoria Solar - CDMX (Km)")
    ax.legend()
    
    plt.show()
    
    
def contar_minimodulos(limite, A, B):
    """
    Cuenta cuántas veces cabe A en el límite, sumando B en cada iteración.
    
    :param limite: Número límite superior
    :param A: Valor inicial
    :param B: Incremento en cada paso
    :return: Cantidad de veces que A se suma hasta alcanzar el límite
    """
    if A > limite:
        return 0  # Si A ya es mayor que el límite, no se hacen iteraciones
    if B <= 0:
        raise ValueError("El incremento B debe ser mayor que 0.")

    contadorSecuencia = 0
    minimodulo = 0
    contador = 0  # Inicializa el contador de iteraciones

    while contadorSecuencia <= limite:
        # print(contadorSecuencia)  # Imprimir el estado actual
        
        if contador % 2 != 0:  # Si el contador es impar, suma A
            contadorSecuencia += A
            minimodulo += 1
        else:  # Si el contador es par, suma B
            contadorSecuencia += B

        contador += 1  # Incrementar el contador en cada iteración

    return minimodulo
    


def Grafica_Invernadero(ax, ancho, largo, altura_pared, 
                        inclinacion_techo):
    
    # Altura máxima del techo (altura de la cumbrera)
    altura_techo = altura_pared + (ancho / 2) * np.tan(np.radians(inclinacion_techo))
    
    # Coordenadas de los vértices
    # Base del invernadero (rectángulo)
    x_base = [-ancho/2, ancho/2, ancho/2, -ancho/2]
    y_base = [-largo/2, -largo/2, largo/2, largo/2]
    z_base = [0, 0, 0, 0]
    
    # Paredes laterales
    x_pared = [-ancho/2, ancho/2, ancho/2, -ancho/2]
    y_pared = [-largo/2, -largo/2, largo/2, largo/2]
    z_pared = [altura_pared, altura_pared, altura_pared, altura_pared]
    
    # Cumbrera del techo (punto más alto del techo)
    x_cumbrera = [0, 0]
    y_cumbrera = [-largo/2, largo/2]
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



    
'''
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def graficar_plano(p1, p2, p3):
    # Convertir los puntos a arreglos numpy
    p1, p2, p3 = np.array(p1), np.array(p2), np.array(p3)
    
    # Calcular vectores del plano
    v1 = p2 - p1
    v2 = p3 - p1
    
    # Producto cruzado para obtener la normal
    normal = np.cross(v1, v2)
    d = -np.dot(normal, p1)  # Constante del plano

    # Crear la malla para el plano
    xx, yy = np.meshgrid(np.linspace(-10, 10, 10), np.linspace(-10, 10, 10))
    zz = (-normal[0] * xx - normal[1] * yy - d) / normal[2]

    # Graficar
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Dibujar el plano
    ax.plot_surface(xx, yy, zz, alpha=0.5, rstride=100, cstride=100, color='cyan')

    # Dibujar los puntos
    ax.scatter(*p1, color='red', label='P1')
    ax.scatter(*p2, color='green', label='P2')
    ax.scatter(*p3, color='blue', label='P3')

    # Configurar etiquetas
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.legend()

    plt.show()

# Ejemplo de uso con 3 puntos
punto1 = (1, 1, 1)
punto2 = (3, 3, 1)
punto3 = (1, 3, 1)

graficar_plano(punto1, punto2, punto3)
'''