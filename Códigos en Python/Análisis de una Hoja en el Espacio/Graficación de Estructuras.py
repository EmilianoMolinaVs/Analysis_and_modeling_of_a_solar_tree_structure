# Este código contiene unicamente el método para graficar estructuras en el espacio

import cv2 
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline
import numpy as np
import pandas as pd

# Clase Hoja. Métodos para creación de hojas

class Hoja: 
    
    # Atributos de la Hoja
    Tipo = ''
    Angulo = ''
    Datos = []
    Nombre = ''
    
    # Métodos de la hoja
    def Graficar(self):
        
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
        
        
        # --- --- --- INICIO DEL OBJETO --- --- ---
        
        # Lectura de la imagen en escala de grises
        img0=cv2.imread(self.Tipo, 0) 
        cv2.waitKey(0) 
        cv2.destroyAllWindows() 
        
        # Binarización de la imagen      
        _, img1 = cv2.threshold(img0, 225, 1, cv2.THRESH_BINARY_INV)
        
        # Recorte de la imagen
        img2 = cut_img(img1)
        
        # Cálculo del área
        area = get_area(img2, self.Datos[4])
        print(f"Area de la hoja: {area}")
        
        # Rotación de la imagen
        img4 = rotate_image(img1, self.Angulo) 
        
        # Recorte de la imagen
        img = cut_img(img4)
        
        filas,columnas = img.shape
        
        #Límites de las variables X y Y
        limiteMinX = - self.Datos[4] / 2
        limiteMaxX = self.Datos[4] / 2
        limiteMinY = - self.Datos[4] / 2
        limiteMaxY = self.Datos[4] / 2
        
        #Creación de la malla
        X = np.linspace(limiteMinX, limiteMaxX, columnas) #puntos columnas
        Y = np.linspace(limiteMinY, limiteMaxY, filas) #puntos filas
        X,Y = np.meshgrid(X,Y)
        
        A = img*X
        B = img*Y
        Z = Paraboloide(A, B, self.Datos[3])
        
        # Convierte la matriz a un DataFrame de pandas
        df = pd.DataFrame(Z)

        # Guarda el DataFrame en un archivo de Excel
        df.to_excel(str(self.Nombre) + ".xlsx", index=False, header=False)
        
        for i in range(len(A)):
            for j in range(len(A[i])):
                    A[i][j] += self.Datos[0] 
                    
        for i in range(len(B)):
            for j in range(len(B[i])):
                    B[i][j] += self.Datos[1]
                    
        for i in range(len(Z)):
            for j in range(len(Z[i])):
                    Z[i][j] += self.Datos[2]
        
        
        #Gráfica de la Superficie
        Rama.plot_surface(A, B, Z, alpha=0.5, color=plt.cm.viridis(0.5))
        
        return area
        
        
#   -----           -----           -----           -----
        
# Creación de Ventana
fig = plt.figure()
Rama = plt.axes(projection='3d')

#----                   GRÁFICA LÍNEA PUNTEADA
def Trayectoria_Sol():
    # Definir los puntos
    points = np.array([
        [10 * np.sqrt(3), 0, 10],
        [10, 0, 10 * np.sqrt(3)],
        [0, 0, 20],
        [-10, 0, 10 * np.sqrt(3)],
        [-10 * np.sqrt(3), 0, 10]
    ])

    # Extraer las coordenadas X, Y, Z
    x = points[:, 0]
    y = points[:, 1]
    z = points[:, 2]

    # Generar un parámetro de distancia para la interpolación
    t = np.linspace(0, 1, len(x))

    # Crear una interpolación spline para suavizar la curva
    t_new = np.linspace(0, 1, 300)  # Más puntos para suavizar
    spl_x = make_interp_spline(t, x)(t_new)
    spl_y = make_interp_spline(t, y)(t_new)
    spl_z = make_interp_spline(t, z)(t_new)

    # Graficar la curva suave con estilo de línea punteada
    Rama.plot(spl_x, spl_y, spl_z, linestyle='--', color='b', linewidth=1, label='Curva suave')

    # Configurar las etiquetas de los ejes
    Rama.set_xlabel('X')
    Rama.set_ylabel('Y')
    Rama.set_zlabel('Z')

    # Mostrar leyenda y gráfica
    plt.show()

Trayectoria_Sol()

#----                  GRÁFICA RAMA PRINCIPAL
def Graph_mainbranch():
    
    # Parámetros de la espiral
    h = 5        # Altura
    n = 30          # No. Espirales
    R0 = 0.5        # Radio Inicial
    k = R0 / (2 * n * np.pi)
    c = h / (2 * n * np.pi)
    t = np.linspace(0, 2 * n * np.pi, 1000)

    # Ecuaciones paramétricas
    x = (R0 - k * t) * np.cos(t)
    y = (R0 - k * t) * np.sin(t)
    z = c * t
    
    Rama.plot(x, y, z, linewidth = 1, color=plt.cm.viridis(0.5))
    
Graph_mainbranch()


#----                      GRÁFICA SOL
def Graph_Sun(Posicion_Sol, radio):
    
    #----  Definición de theta, phi y el radio | Coordenadas Esféricas
    theta = np.arange(0, 2*np.pi, 0.01)
    sigma = np.arange(0, np.pi ,0.01)
    theta,phi = np.meshgrid(theta, sigma)       
    
    #----  Ecuaciones de la esfera en coordenadas esféricas
    X_Esfera = radio * np.sin(phi) * np.cos(theta) + Posicion_Sol[0]
    Y_Esfera = radio * np.sin(phi) * np.sin(theta) + Posicion_Sol[1]
    Z_Esfera = radio * np.cos(phi) + Posicion_Sol[2]
    
    #----  Gráfica de la Esfera || Sol
    Rama.plot_surface(X_Esfera, Y_Esfera, Z_Esfera, alpha = 0.7, color = "#FFBF00")
    Rama.text(Posicion_Sol[0]-1.5, Posicion_Sol[1], Posicion_Sol[2] + 2, 
               f'({round(Posicion_Sol[0], 1)}, {Posicion_Sol[1]}, {round(Posicion_Sol[2])})', color='red')
    
    # Rama.text(Posicion_Sol[0]-1.5, Posicion_Sol[1], Posicion_Sol[2] + 2, 'Sun', color='red')
    
    
Posicion_Sol = [0, 0, 20]    
Graph_Sun(Posicion_Sol, 1.5)


#----                      GRÁFICA DE HOJAS
# Construcción de Hojas: Datos[x, y, z, Curvatura, Longitud]


# Hoja 1
Hoja1 = Hoja()
Hoja1.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja1.Datos = [0, -1.2, 5.3, -6, 3]
Hoja1.Angulo = 0
Hoja1.Nombre = "Hoja_Arbol_1"
Area1 = Hoja1.Graficar()

# Hoja 2
Hoja2 = Hoja()
Hoja2.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja2.Datos = [-1.4, 0, 5.3, -6, 3]
Hoja2.Angulo = 90
Hoja2.Nombre = "Hoja_Arbol_1"
Area2 = Hoja2.Graficar()

# Hoja 3
Hoja3 = Hoja()
Hoja3.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja3.Datos = [0, 1.2, 5.3, -6, 3]
Hoja3.Angulo = 180
Hoja3.Nombre = "Hoja_Arbol_1"
Area3 = Hoja3.Graficar()

# Hoja 4
Hoja4 = Hoja()
Hoja4.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja4.Datos = [1.4, 0, 5.3, -6, 3]
Hoja4.Angulo = 270
Hoja4.Nombre = "Hoja_Arbol_1"
Area4 = Hoja4.Graficar()

# Hoja 5
Hoja5 = Hoja()
Hoja5.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja5.Datos = [-1, -0.83, 5.3, -6, 3]
Hoja5.Angulo = 45
Hoja5.Nombre = "Hoja_Arbol_1"
Area5 = Hoja5.Graficar()

# Hoja 6
Hoja6 = Hoja()
Hoja6.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja6.Datos = [-1, 0.83, 5.3, -6, 3]
Hoja6.Angulo = 135
Hoja6.Nombre = "Hoja_Arbol_1"
Area6 = Hoja6.Graficar()


# Hoja 7
Hoja7 = Hoja()
Hoja7.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja7.Datos = [1, 0.83, 5.3, -6, 3]
Hoja7.Angulo = 225
Hoja7.Nombre = "Hoja_Arbol_1"
Area7 = Hoja7.Graficar()

# Hoja 8
Hoja8 = Hoja()
Hoja8.Tipo = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja8.Datos = [1, -0.83, 5.3, -6, 3]
Hoja8.Angulo = 315
Hoja8.Nombre = "Hoja_Arbol_1"
Area8 = Hoja8.Graficar()


'''
# Hoja 1
Hoja1 = Hoja()
Hoja1.Tipo = "ModelosHojas\Hoja.jpg"
Hoja1.Datos = [2.5, -2.3, 6.2, -5, 4]
Hoja1.Angulo = 90
Hoja1.Nombre = "1"
Area1 = Hoja1.Graficar()


# Objeto Hoja 2
Hoja2 = Hoja()
Hoja2.Tipo = "ModelosHojas\Hoja1.jpg"
Hoja2.Datos = [-4, -2.6, 5.5, -5, 4]
Hoja2.Angulo = 15
Hoja2.Nombre = "2"
Area2 = Hoja2.Graficar()

# Objeto Hoja 3
Hoja3 = Hoja()
Hoja3.Tipo = "ModelosHojas\Hoja2.jpg"
Hoja3.Datos = [0, 0.8, 6, -5, 4]
Hoja3.Angulo = 0
Hoja3.Nombre = "3"
Area3 = Hoja3.Graficar()
'''

#----                      PROPIEDADES DE LA GRÁFICA
Rama.set_title("Solar Tree Structure", fontsize = 14, fontweight = "bold")
fig.text(0.5, 0.03, 'Sun angle: 90 deg', color='blue', fontsize=12, ha='center')
Rama.set_xlabel('X Axis',color="black")
Rama.set_ylabel('Y Axis',color="blue")
Rama.set_zlabel('Z Axis',color="red")
Rama.set_xlim(-4, 4)
Rama.set_ylim(-4, 4)
Rama.set_zlim(-1, 7)
Rama.grid(False)




