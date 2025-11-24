# Codigo de respaldo de "Analisis de Estructuras"


# Este código calcula el ángulo de incidencia sobre una superficie plana

import matplotlib.pyplot as plt
import numpy as np
import math
import Funciones
from math import radians, sin, cos, degrees
from tabulate import tabulate
from openpyxl import Workbook


# Funciones del programa

def Grafica_Potencia(data):

    # Extraer los primeros y últimos elementos
    x_values = [row[0] for row in data]
    y_values = [row[-1] for row in data]
    
    # Graficar
    plt.figure(figsize=(6, 4))
    plt.plot(x_values, y_values, marker='o', linestyle='-', color="blue", label="Datos")
    plt.xlabel("Hora")
    plt.ylabel("Potencia [W]")
    plt.title(f"Potencia de Salida {fecha}")
    plt.grid(True)
    plt.show()
    
    
def No_minimodulos(anchoInv, largoInv, ancho, largo, espacio):
    
    nmini_m_ancho = Funciones.contar_minimodulos(anchoInv, ancho, espacio)
    nmini_m_largo = Funciones.contar_minimodulos(largoInv, largo, espacio)
    n_minimodulos = nmini_m_ancho * nmini_m_largo
    
    return n_minimodulos


def Grafica_Trayectoria_Sol(ax, h1, h2):
        
    # Calcula el día del año correpondiente a la fecha
    dia = Funciones.fecha_to_dia(fecha)
    declination = Funciones.declinacion_solar(dia)
    
    # Generar datos para el día completo
    vector_hours = np.linspace(h1, h2, 100)  # De 0 a 24 horas
    altitudes = []
    azimuths = []
    
    for hour in vector_hours:
        H = 15 * (hour - 12)  # Ángulo horario en grados
        altitude = Funciones.calculate_altitude(latitud, declination, H)
        azimuth = Funciones.calculate_azimuth(latitud, declination, H)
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

    ax.plot(x, y, z, color="blue", alpha=0.5, linestyle='--')


    


# Clase Hoja. Métodos para creación de hojas

class Modulo: 
    
    # ---- Atributos de la Hoja
    Posicion = ''
    
    # ---- Método para Graficar el plano del Techo
    def Grafica_Celda(self):
        
        p1 = self.Posicion[0]
        p2 = self.Posicion[1]
        p3 = self.Posicion[2]
        
        # Convertir los puntos a arreglos numpy
        p1, p2, p3 = np.array(p1), np.array(p2), np.array(p3)
        
        # Calcular vectores del plano
        v1 = p2 - p1
        v2 = p3 - p1
        
        # Producto cruzado para obtener la normal
        normal_plano = np.cross(v1, v2)
        d = -np.dot(normal_plano, p1)  # Constante del plano
        
        # Verificar si los puntos son colineales (la normal sería un vector nulo)
        if np.all(normal_plano == 0):
            raise ValueError("Los tres puntos son colineales y no definen un plano.")
        
        # Producto cruzado
        # cross_product = np.cross(v1, v2)
        
        # --- Cálculo del área
        area = ancho/2 * (1/math.cos(radians(angulo))) * largo
    
        # Crear la malla para el plano
        xx, yy = np.meshgrid(np.linspace(0, p1[0], 10), np.linspace(-p2[1], p2[1], 10))
        zz = (-normal_plano[0] * xx - normal_plano[1] * yy - d) / normal_plano[2]
    
        # Dibujar el plano
        Inv.plot_surface(xx, yy, zz, alpha=0.5, cmap='viridis')
    
        return normal_plano, area
        

        
    # Método que devuelve la posición del Sol en la hora especificada    
    def Posicion_Sol(self, ax, hora, normal, Area):
        
        p1 = self.Posicion[0]
        p2 = self.Posicion[1]
        p3 = self.Posicion[2]
        
        # Convertir los puntos a arreglos numpy
        p1, p2, p3 = np.array(p1), np.array(p2), np.array(p3)
        
        # Calcula el día del año correpondiente a la fecha
        dia = Funciones.fecha_to_dia(fecha)
        declination = Funciones.declinacion_solar(dia)
        
        H = 15 * (hora - 12)  # Ángulo horario en grados
        Alt = radians(Funciones.calculate_altitude(latitud, declination, H))
        Azi = radians(Funciones.calculate_azimuth(latitud, declination, H))
        Zenith = 90 - degrees(Alt)
        x = round((R * cos(Alt) * sin(Azi)), 3)  # Proyección en X
        y = round((R * cos(Alt) * cos(Azi)), 3)  # Proyección en Y
        z = round((R * sin(Alt)), 3)  # Altitud
        v = [x, y, z]
        
        ax.scatter(x, y, z, color='#f5b041', s=100) #, label='Posición Sol')
        ax.text(x, y, z + 3, 'Sol', color='red')
        
        # print(f"La posición actual del Sol es: {x, y, z}")
        
        # Sección de Intersección con el plano ----
        
        A, B, C = normal         # Coeficientes del plano
        D = -np.dot(normal, p1)
        x0, y0, z0 = p1[0]/2, 0, alto-0.1     # Punto inicial de la línea
        vx, vy, vz = v           # Vector dirección de la línea

        # Numerador y denominador para calcular t
        numerador = -(A * x0 + B * y0 + C * z0 + D)
        denominador = A * vx + B * vy + C * vz

        if denominador == 0:
            if numerador == 0:
                # print("La línea está contenida en el plano.")
                Potencia = 0
                
            else:
                # print("La línea es paralela al plano y no lo intersecta.")
                Potencia = 0
                
        else:
            t = numerador / denominador
            # print(f"valor de t: {t} en la hora {hora}")
            
            if t<0: 
                Potencia = 0
                phi = 0
                
            else:
                # Punto de intersección
                punto_interseccion = (
                    round(x0 + t * vx, 3),
                    round(y0 + t * vy, 3),
                    round(z0 + t * vz, 3)
                )
    
                
                # print(f"La línea intersecta el plano en el punto {punto_interseccion}.")
    
                # Calcular el cuarto vértice del rectángulo
                # p4 = p3 + (p2 - p1)
            
                # Definir los vectores del rectángulo
                v1 = p2 - p1  # Vector de p1 a p2
                v2 = p3 - p1  # Vector de p1 a p3
            
                # Calcular los coeficientes de combinación lineal (barycentric coordinates)
                v_punto = punto_interseccion - p1  # Vector de p1 al punto de intersección
            
                # Proyectar el punto sobre los vectores base del rectángulo
                alpha = np.dot(v_punto, v1) / np.dot(v1, v1)
                beta = np.dot(v_punto, v2) / np.dot(v2, v2)
            
                # Verificar si las coordenadas están dentro del rango [0,1]
                # return (0 <= alpha <= 1) and (0 <= beta <= 1)
                if (0 <= alpha <= 1) and (0 <= beta <= 1) == True:
                
                    #----  Obtención del ángulo de incidencia
                    MagnitudV = np.linalg.norm(v)
                    MagnitudN = np.linalg.norm(normal)
                    ProductoPunto = abs(np.dot(v, normal))
                    
                    theta = math.acos(ProductoPunto/(MagnitudN * MagnitudV)) * (180/math.pi)
                    phi = 90 - theta
                    
                    Potencia_Entrada = Funciones.potencia_solar(Zenith)
                    # print(f"La potencia es: {Potencia_Entrada} para zenith: {Zenith}")
                    Potencia = Potencia_Entrada * Area * math.sin(np.radians(phi)) * Eficiencia
                
                else:
                    Potencia = 0
                    phi = 0
                
        # a = [hora, v, phi, Potencia] #, phi]
        a = [hora, Potencia]
        return a
        # data.append(a)















#----                      EJECUCIÓN DEL PROGRAMA

# --- Datos de Análisis ---
inicio = 6              # Amanecer
fin = 18                 # Atardecer
# Potencia_Entrada = 1000  # [W/m^2]
Eficiencia = 12/100      # [Eficiencia %]

# --- Datos del Modelo ---
latitud = 0              # Latitud de CDMX 19.4326
longitud = -99.1332      # Longitud de CDMX -99.1332
# fecha = "2025-03-21"     # Fecha en formato YYYY-MM-DD
R = 4                    # Distancia Tierra Sol en Km 6350
Frecuencia = 1           # Frecuencia de muestreo

# --- Datos de la celda ---
ancho = 1
largo = 1
alto = 1
angulo = 0

# --- Datos del Invernadero ---
anchoInv = 6
largoInv = 10


    


# Definición de la tabla de datos
# headers = ["Hora", "Sol", "Theta", "Potencia"] #, "Theta Incidente"]
headers = ["Hora", "Potencia"] #, "Theta Incidente"]
data_celda1, data_celda2 = [], []
data_celdaT = []
data_Inv = []

# Crear un nuevo libro de Excel y seleccionar la hoja activa
wb = Workbook()
ws = wb.active
ws.title = "Datos Potencia Anual"
ws.cell(row=1, column=1, value="Hora")

# Creación de la ventana de graficación
fig = plt.figure()
Inv = plt.axes(projection='3d')

# Funciones Constructor Invernadero y Trayectoria
Funciones.Grafica_Invernadero(Inv, ancho, largo, alto, angulo)    # (Inv, ancho, largo, alto, theta)


#  --- Creación de Objetos Celdas Solares
Celda1 = Modulo()
Celda1.Posicion = [[ancho/2, -largo/2, alto], [ancho/2, largo/2, alto], 
                   [0, 0, alto + ancho/2 * np.tan(np.radians(angulo))]]
n1, a1 = Celda1.Grafica_Celda()

Celda2 = Modulo()
Celda2.Posicion = [[-ancho/2, -largo/2, alto], [-ancho/2, largo/2, alto], 
                   [0, 0, alto + ancho/2 * np.tan(np.radians(angulo))]] 
n2, a2 = Celda2.Grafica_Celda()

    


# No_minimodulos(anchoInv, largoInv, ancho, largo, espacio)
n_minimodulos = No_minimodulos(anchoInv, largoInv, ancho, largo, 1)
# i_filas = 2
# i_colum = 2


for j in range(1, 13):  # De 1 a 12. Enero - Diciembre
    # print(f"{i:02d}")  # Formato de dos dígitos
    mes = "{:02d}".format(j)
    fecha = "2025-" + str(mes) + "-21"
    Grafica_Trayectoria_Sol(Inv, inicio, fin) # (ax, amanecer, atardecer)
    ws.cell(row=1, column=j+1, value=fecha)

    # Bucle para animar el movimiento
    for i in np.arange(inicio, fin + 1, 1):
        ws.cell(row=i-4, column=1, value=i) #corregir el iterador
        Potencia1 = Celda1.Posicion_Sol(Inv, i, n1, a1)
        Potencia2 = Celda2.Posicion_Sol(Inv, i, n2, a2)
        data_celda1.append(Potencia1)
        data_celda2.append(Potencia2)

        plt.draw()
        plt.pause(0.2)  # Pausa ms
        
    data_celdaT = [fila[:] for fila in data_celda1]  # Copia cada sublista individualmente
    data_Inv = [fila[:] for fila in data_celda1]  # Copia cada sublista individualmente
    
    for k in range(len(data_celdaT)):
        data_celdaT[k][-1] = data_celda1[k][-1] + data_celda2[k][-1]
        ws.cell(row=1, column=j+1, value=fecha)
        # data_Inv[k][-1] = data_celdaT[k][-1] * n_minimodulos
        ws.cell(row=k+2, column=j+1, value=data_celdaT[k][-1]) 

    
    Grafica_Potencia(data_celdaT)
    
    data_celda1, data_celda2, data_celdaT = [], [], []
    # i_colum += 1


fig.text(0.5, 0.03, f'Fecha: {fecha}', color='blue', fontsize=11, ha='center')
# print(tabulate(data_celdaT, headers=headers, tablefmt="grid"))

# Configuración de etiquetas y límites
Inv.set_xlim([-3, 3])  # Límite en X
Inv.set_ylim([-3, 3]) # Límite en Y
Inv.set_zlim([0, 6])  # Límite en Z

Inv.set_xlabel("Oeste <- -> Este")
Inv.set_ylabel("(-) Norte | (+) Sur")
Inv.set_zlabel("Altitud [m]")
Inv.set_title("Trayectoria Solar - CDMX")
# Inv.legend()

# Grafica_Potencia(data_celda1)
# Grafica_Potencia(data_celda2)
# Grafica_Potencia(data_Inv)

# Guardar el archivo
wb.save("datos_columnas.xlsx")

print("Datos guardados en 'datos_columnas.xlsx'")