# GRAFICACIÓN DE UNA RAMA DE ÁRBOL. CÓDIGO 1

import cv2 
import matplotlib.pyplot as plt
import numpy as np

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
        
        #Límites de las variables X y Y
        limiteMinX = -2
        limiteMaxX = 2
        limiteMinY = -2
        limiteMaxY = 2
        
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
        Rama.plot_surface(A, B, Z, alpha=0.6, color = "#FA8072")
        
         
        
        
#   -----           -----           -----           -----
        
#Gráfica del tronco
fig = plt.figure()
Rama = plt.axes(projection='3d')

# Rama
t = np.linspace(-0.2, 1, 50) + 5
xx = 10 * np.cos(t) - 5
yy = np.sin(t)
Rama.plot(xx, yy, t, linewidth = 3, color = "#935116")

# Objeto Hoja 1
Hoja1 = Hoja()
Hoja1.x = 4.5
Hoja1.y = -2
Hoja1.z = 6.5
Hoja1.c = -5
Hoja1.Vista = "Hoja3_0.jpg"
Hoja1.Graficar()

# Objeto Hoja 2
Hoja2 = Hoja()
Hoja2.x = -4
Hoja2.y = -2.6
Hoja2.z = 5.5
Hoja2.c = -5
Hoja2.Vista = "Hoja1.jpg"
Hoja2.Graficar()

# Objeto Hoja 3
Hoja3 = Hoja()
Hoja3.x = 0
Hoja3.y = 0.8
Hoja3.z = 6
Hoja3.c = -5
Hoja3.Vista = "Hoja2.jpg"
Hoja3.Graficar()

# Propiedades de la gráfica
Rama.set_title("Modelo de una rama", fontsize = 14, fontweight = "bold")
Rama.set_xlabel('Eje X',color="black")
Rama.set_ylabel('Eje Y',color="blue")
Rama.set_zlabel('Eje Z',color="red")
Rama.set_xlim(-5,5)
Rama.set_ylim(-5,5)
Rama.set_zlim(0,10)



