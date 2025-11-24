# Este código contruye una estructura de árbol con 4 hojas rotadas POO

import cv2 
import matplotlib.pyplot as plt
import numpy as np
#import math
#import openpyxl
#import pandas as pd


# Clase Hoja. Métodos para creación de hojas
class Hoja: 
    
    #Atributos
    x = ''
    y = ''
    z = ''
    c = ''
    Vista = ''
    
    def Graficar(self):
        img=cv2.imread(self.Vista,0) 
        cv2.waitKey(0) 
        cv2.destroyAllWindows() 
    
        for i in range(len(img)):
            for j in range(len(img[i])):
                f = img[i][j]
                if f>225:
                    img[i][j] = 0
                else:
                    img[i][j] = 1       
                    
        filas,columnas = img.shape
        
        #Lí­mites de las variables X y Y
        limiteMinX = -1
        limiteMaxX = 1
        limiteMinY = -1
        limiteMaxY = 1
        
        #Creación de malla
        X = np.linspace(limiteMinX, limiteMaxX, columnas) #puntos columnas
        Y = np.linspace(limiteMinY, limiteMaxY, filas) #puntos filas
        X,Y = np.meshgrid(X,Y)
        
        #Función del paraboloide
        def Paraboloide(a,b,c):
            return (a**2 + b**2) / c
        
        A = img*X
        B = img*Y
        Z = Paraboloide(A,B,self.c)
        
        for i in range(len(A)):
            for j in range(len(A[i])):
                    A[i][j] += self.x 
                    
        for i in range(len(B)):
            for j in range(len(B[i])):
                    B[i][j] += self.y
                    
        for i in range(len(Z)):
            for j in range(len(Z[i])):
                    Z[i][j] += self.z 
        
        
        #Gráfica de la Superficie
        Grafica.plot_surface(A, B, Z, alpha=0.6, color = "#FA8072")
        
         
        
#   -----           -----           -----           -----
#Gráficas de la ramificaciones
fig = plt.figure()
Grafica = plt.axes(projection='3d')

# Rama principal 
t = np.linspace(0, 1/10*np.pi, 50)
x = -np.cos(t) + 1
y = np.sin(t)
z = 15*t
Grafica.plot(x, y, z, linewidth = 3, color = "#935116")


#   -----           -----           -----           -----
#Gráficas de las hojas
  
# Objeto Hoja 1
Hoja1R1 = Hoja()
Hoja1R1.x = 0.85
Hoja1R1.y = 0.065
Hoja1R1.z = 1.5
Hoja1R1.c = -3
Hoja1R1.Vista = "Hoja3_0.jpg"
Hoja1R1.Graficar()

# Objeto Hoja 2
Hoja2R1 = Hoja()
Hoja2R1.x = 0
Hoja2R1.y = -0.7
Hoja2R1.z = 2.5
Hoja2R1.c = -3
Hoja2R1.Vista = "Hoja3_90.jpg"
Hoja2R1.Graficar()

# Objeto Hoja 3
Hoja3R1 = Hoja()
Hoja3R1.x = -0.85
Hoja3R1.y = 0.25
Hoja3R1.z = 3.5
Hoja3R1.c = -3
Hoja3R1.Vista = "Hoja3_180.jpg"
Hoja3R1.Graficar()

# Objeto Hoja 3
Hoja3R1 = Hoja()
Hoja3R1.x = 0.08
Hoja3R1.y = 1.1
Hoja3R1.z = 4.5
Hoja3R1.c = -3
Hoja3R1.Vista = "Hoja3_270.jpg"
Hoja3R1.Graficar()


#----                      GRÁFICA SOL

Posicion_Sol = [3,3,6]

#----  Definición de theta, phi y el radio | Coordenadas Esféricas
radio = 0.7
theta = np.arange(0,2*np.pi,0.01)
sigma = np.arange(0,np.pi,0.01)
theta,phi = np.meshgrid(theta,sigma)       

#----  Ecuaciones de la esfera en coordenadas esféricas
X_Esfera = radio * np.sin(phi) * np.cos(theta) + Posicion_Sol[0]
Y_Esfera = radio * np.sin(phi) * np.sin(theta) + Posicion_Sol[1]
Z_Esfera = radio * np.cos(phi) + Posicion_Sol[2]

#----  Gráfica de la Esfera || Sol
Grafica.plot_surface(X_Esfera,Y_Esfera,Z_Esfera,alpha = 0.7,color = "#FFBF00")


# Propiedades de la gráfica
Grafica.set_title("Modelo 1 de un árbol", fontsize = 14, fontweight = "bold")
Grafica.set_xlabel('Eje X',color="black")
Grafica.set_ylabel('Eje Y',color="blue")
Grafica.set_zlabel('Eje Z',color="red")
Grafica.set_xlim(-3,3)
Grafica.set_ylim(-3,3)
Grafica.set_zlim(0,6)

