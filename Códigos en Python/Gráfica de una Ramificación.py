# GRAFICACIÓN DE UNA RAMA DE ÁRBOL. CÓDIGO 2 CONTIENE RAMIFICACIONES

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
        limiteMinX = -1.5
        limiteMaxX = 1.5
        limiteMinY = -1.5
        limiteMaxY = 1.5
        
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
#Gráfica de la ramificación
fig = plt.figure()
Rama = plt.axes(projection='3d')

# Rama principal --- LISTA
t = np.linspace(0, np.pi, 50)
x = -10 * np.cos(t)
y = 2 * np.sin(t)
z = -t
Rama.plot(x, y, z, linewidth = 3, color = "#935116")

# Rama 1
t1 = np.linspace(0, np.pi/3, 50)
x1 = -10 * np.cos(t1) + 5
y1 = 5 * np.sin(t1) + np.sqrt(3)
z1 = -0.5*t1 - np.pi/3
Rama.plot(x1, y1, z1, linewidth = 3, color = "#935116")

# Rama 2
t2 = np.linspace(0, np.pi/3, 50)
x2 = -10 * np.cos(t2) + 10 + 5*(np.sqrt(2) - np.sqrt(6))/2
y2 = -5 * np.sin(t2) + (np.sqrt(2) + np.sqrt(6))/2
z2 = -0.5*t2 - 5*np.pi/12
Rama.plot(x2, y2, z2, linewidth = 3, color = "#935116")

# Rama 3
t3 = np.linspace(0, np.pi/4, 50)
x3 = -10 * np.cos(t3) + 10
y3 = 5 * np.sin(t3) + 2
z3 = -0.5*t3 - np.pi/2
Rama.plot(x3, y3, z3, linewidth = 3, color = "#935116")

# Rama 4
t4 = np.linspace(0, np.pi/4, 50)
x4 = -10 * np.cos(t4) + 10 + 5*(np.sqrt(6) - np.sqrt(2))/2
y4 = -5 * np.sin(t4) + (np.sqrt(2) + np.sqrt(6))/2
z4 = -0.5*t4 - 7*np.pi/12
Rama.plot(x4, y4, z4, linewidth = 3, color = "#935116")

# Rama 5
t5 = np.linspace(0, np.pi/5, 50)
x5 = -10 * np.cos(t5) + 15
y5 = 5 * np.sin(t5) + np.sqrt(3)
z5 = -0.5*t5 - 2*np.pi/3
Rama.plot(x5, y5, z5, linewidth = 3, color = "#935116")

# Rama 6
t6 = np.linspace(0, np.pi/6, 50)
x6 = -10 * np.cos(t6) + 10 + 5*np.sqrt(2)
y6 = -5 * np.sin(t6) + np.sqrt(2)
z6 = -0.5*t6 - 3*np.pi/4
Rama.plot(x6, y6, z6, linewidth = 3, color = "#935116")

# Rama 7
t7 = np.linspace(0, np.pi/7, 50)
x7 = -10 * np.cos(t7) + 10 + 5*np.sqrt(3)
y7 = 5 * np.sin(t7) + 1
z7 = -0.5*t7 - 5*np.pi/6
Rama.plot(x7, y7, z7, linewidth = 3, color = "#935116")


# --- CREACIÓN DE OBJETOS DE RAMA ---

HojasRama1 = 1
HojasRama2 = 1
HojasRama3 = 1
HojasRama4 = 1
HojasRama5 = 1
HojasRama6 = 1
HojasRama7 = 1

# z = origen + 0.45

#Hojas de la Rama 1
if HojasRama1 == 1:
    # Objeto Hoja 1
    Hoja1R1 = Hoja()
    Hoja1R1.x = -6
    Hoja1R1.y = 3.65
    Hoja1R1.z = -0.7
    Hoja1R1.c = -5
    Hoja1R1.Vista = "Hoja3_225.jpg"
    Hoja1R1.Graficar()

    # Objeto Hoja 2
    Hoja2R1 = Hoja()
    Hoja2R1.x = -3
    Hoja2R1.y = 3.5
    Hoja2R1.z = -0.8
    Hoja2R1.c = -5
    Hoja2R1.Vista = "Hoja3_0.jpg"
    Hoja2R1.Graficar()
    
    # Objeto Hoja 3
    Hoja3R1 = Hoja()
    Hoja3R1.x = -2.8   
    Hoja3R1.y = 6.11
    Hoja3R1.z = -0.9
    Hoja3R1.c = -5
    Hoja3R1.Vista = "Hoja3_270.jpg"
    Hoja3R1.Graficar()
    
    # Objeto Hoja 4
    Hoja4R1 = Hoja()
    Hoja4R1.x = 0
    Hoja4R1.y = 4.5
    Hoja4R1.z = -1
    Hoja4R1.c = -5
    Hoja4R1.Vista = "Hoja3_45.jpg"
    Hoja4R1.Graficar()
    
    # Objeto Hoja 5
    Hoja5R1 = Hoja()
    Hoja5R1.x = 1
    Hoja5R1.y = 7.1
    Hoja5R1.z = -1.1
    Hoja5R1.c = -5
    Hoja5R1.Vista = "Hoja3_315.jpg"
    Hoja5R1.Graficar()
  
  
#Hojas de la Rama 2       
if HojasRama2 == 1: 
   # Objeto Hoja 1
   Hoja1R2 = Hoja()
   Hoja1R2.x = -3.36
   Hoja1R2.y = -0.4
   Hoja1R2.z = -0.95
   Hoja1R2.c = -5
   Hoja1R2.Vista = "Hoja3_135.jpg"
   Hoja1R2.Graficar()

   # Objeto Hoja 2
   Hoja2R2 = Hoja()
   Hoja2R2.x = -0.5
   Hoja2R2.y = -0.10
   Hoja2R2.z = -1.06
   Hoja2R2.c = -5
   Hoja2R2.Vista = "Hoja3_0.jpg"
   Hoja2R2.Graficar()
   
   # Objeto Hoja 3
   Hoja3R2 = Hoja()
   Hoja3R2.x = 1.5
   Hoja3R2.y = -3.3
   Hoja3R2.z = -1.5
   Hoja3R2.c = -5
   Hoja3R2.Vista = "Hoja3_90.jpg"
   Hoja3R2.Graficar()
   

#Hojas de la Rama 3       
if HojasRama3 == 1:
    # Objeto Hoja 1
    #Hoja1R3 = Hoja()
    #Hoja1R3.x = -1
   # Hoja1R3.y = 4
    #Hoja1R3.z = -1.21
   # Hoja1R3.c = -5
   # Hoja1R3.Vista = "Hoja3_225.jpg"
   # Hoja1R3.Graficar()

    # Objeto Hoja 2
    Hoja2R3 = Hoja()
    Hoja2R3.x = 1.8
    Hoja2R3.y = 3.5
    Hoja2R3.z = -1.35
    Hoja2R3.c = -5
    Hoja2R3.Vista = "Hoja3_0.jpg"
    Hoja2R3.Graficar()
    
    # Objeto Hoja 3
  #  Hoja3R3 = Hoja()
  #  Hoja3R3.x = 1.68
  #  Hoja3R3.y = 6
  #  Hoja3R3.z = -1.44
  #  Hoja3R3.c = -5
  #  Hoja3R3.Vista = "Hoja3_270.jpg"
  #  Hoja3R3.Graficar()
    
    # Objeto Hoja 4
    Hoja4R3 = Hoja()
    Hoja4R3.x = 4.2
    Hoja4R3.y = 5.5
    Hoja4R3.z = -1.6
    Hoja4R3.c = -5
    Hoja4R3.Vista = "Hoja3_0.jpg"
    Hoja4R3.Graficar()
    

#Hojas de la Rama 4         
if HojasRama4 == 1:
    # Objeto Hoja 1
    Hoja1R4 = Hoja()
    Hoja1R4.x = 1.8
    Hoja1R4.y = -0.5
    Hoja1R4.z = -1.48
    Hoja1R4.c = -5
    Hoja1R4.Vista = "Hoja3_135.jpg"
    Hoja1R4.Graficar()

    # Objeto Hoja 2
    Hoja2R4 = Hoja()
    Hoja2R4.x = 4.55
    Hoja2R4.y = 0.01
    Hoja2R4.z = -1.58
    Hoja2R4.c = -5
    Hoja2R4.Vista = "Hoja3_0.jpg"
    Hoja2R4.Graficar()
    
    # Objeto Hoja 3
    Hoja3R4 = Hoja()
    Hoja3R4.x = 5
    Hoja3R4.y = -2.8
    Hoja3R4.z = -1.68
    Hoja3R4.c = -5
    Hoja3R4.Vista = "Hoja3_90.jpg"
    Hoja3R4.Graficar()


#Hojas de la Rama 5
if HojasRama5 == 1:
    # Objeto Hoja 1
    Hoja1R5 = Hoja()
    Hoja1R5.x = 6.6
    Hoja1R5.y = 3
    Hoja1R5.z = -1.8
    Hoja1R5.c = -5
    Hoja1R5.Vista = "Hoja3_0.jpg"
    Hoja1R5.Graficar()
    
    # Objeto Hoja 2
    Hoja2R5 = Hoja()
    Hoja2R5.x = 8
    Hoja2R5.y = 5.8
    Hoja2R5.z = -2.1
    Hoja2R5.c = -5
    Hoja2R5.Vista = "Hoja3_315.jpg"
    Hoja2R5.Graficar()
    

#Hojas de la Rama 6
if HojasRama6 == 1:
    # Objeto Hoja 1
    Hoja1R6 = Hoja()
    Hoja1R6.x = 7.3
    Hoja1R6.y = -2
    Hoja1R6.z = -2
    Hoja1R6.c = -5
    Hoja1R6.Vista = "Hoja3_135.jpg"
    Hoja1R6.Graficar()
    
    # Objeto Hoja 2
    Hoja2R6 = Hoja()
    Hoja2R6.x = 11.2
    Hoja2R6.y = 0.3
    Hoja2R6.z = -2.61
    Hoja2R6.c = -5
    Hoja2R6.Vista = "Hoja3_0.jpg"
    Hoja2R6.Graficar()

  
    
#Hojas de la Rama 7
if HojasRama7 == 1:
    # Objeto Hoja 1
    Hoja1R7 = Hoja()
    Hoja1R7.x = 10.5
    Hoja1R7.y = 4
    Hoja1R7.z = -2.5
    Hoja1R7.c = -5
    Hoja1R7.Vista = "Hoja3_315.jpg"
    Hoja1R7.Graficar()



# Propiedades de la gráfica
Rama.set_title("Solar Tree Structure", fontsize = 14, fontweight = "bold")
Rama.set_xlabel('X Axis',color="black")
Rama.set_ylabel('Y Axis',color="blue")
Rama.set_zlabel('Z Axis',color="red")
Rama.set_xlim(1,7)
Rama.set_ylim(-4,3)
Rama.set_zlim(-5,2)
Rama.grid(False)


