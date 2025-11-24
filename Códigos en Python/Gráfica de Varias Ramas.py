# Este código permite graficar una rama y trasladarla a cualquier
# origen O(x, y, z) en el espacio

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
        
        #Lí­mites de las variables X y Y
        limiteMinX = -1.3
        limiteMaxX = 1.3
        limiteMinY = -1.3
        limiteMaxY = 1.3
        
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
#Gráficas de la ramificaciones
fig = plt.figure()
Rama = plt.axes(projection='3d')

# Rama principal 
t = np.linspace(0, np.pi/3, 50)
x = -np.cos(t) + 1
y = np.sin(t)
z = 10*t
Rama.plot(x, y, z, linewidth = 3, color = "#935116")

# Rama 1
t1 = np.linspace(0, np.pi/2, 50)
x1 = -3*np.cos(t1) + 3 + 0.03
y1 = np.sin(t1) + 0.26
z1 = -t1/3 + 2.62
Rama.plot(x1, y1, z1, linewidth = 3, color = "#935116")

# Rama 2
t2 = np.linspace(0, np.pi/2, 50)
x2 = 3*np.cos(t2) - 3 + 0.03
y2 = -np.sin(t2) + 0.26
z2 = -t2/3 + 2.62
Rama.plot(x2, y2, z2, linewidth = 3, color = "#935116")

# Rama 3
t3 = np.linspace(0, np.pi/2, 50)
x3 = -np.sin(t3) + 0.13
y3 = -3*np.cos(t3) + 3 + 0.5
z3 = -t3/3 + 5.23
Rama.plot(x3, y3, z3, linewidth = 3, color = "#935116")

# Rama 4
t4 = np.linspace(0, np.pi/2, 50)
x4 = np.sin(t4) + 0.13
y4 = 3*np.cos(t4) - 3 + 0.5
z4 = -t4/3 + 5.23
Rama.plot(x4, y4, z4, linewidth = 3, color = "#935116")

# Rama 5
t5 = np.linspace(0, np.pi/3, 50)
x5 = -3*np.cos(t5) + 3 + 0.29
y5 = -np.sin(t5) + 0.7
z5 = -t5/3 + 7.85
Rama.plot(x5, y5, z5, linewidth = 3, color = "#935116")

# Rama 6
t6 = np.linspace(0, np.pi/3, 50)
x6 = 3*np.cos(t6) - 3 + 0.29
y6 = np.sin(t6) + 0.7
z6 = -t6/3 + 7.85
Rama.plot(x6, y6, z6, linewidth = 3, color = "#935116")

# Rama 7
t7 = np.linspace(0, np.pi/4, 50)
x7 = np.sin(t7) + 0.5
y7 = -3*np.cos(t7) + 3 + 0.86
z7 = -t7/3 + 10.47
Rama.plot(x7, y7, z7, linewidth = 3, color = "#935116")

# Rama 8
t8 = np.linspace(0, np.pi/4, 50)
x8 = -np.sin(t8) + 0.5
y8 = 3*np.cos(t8) - 3 + 0.86
z8 = -t8/3 + 10.47
Rama.plot(x8, y8, z8, linewidth = 3, color = "#935116")

#   -----           -----           -----           -----
#Gráficas de las hojas

Rama1 = True; 
Rama2 = True; 
Rama3 = True; 
Rama4 = True; 
Rama5 = True; 
Rama6 = True; 
Rama7 = True; 
Rama8 = True; 


if Rama1 == True:
        
    # Objeto Hoja 1
    Hoja1R1 = Hoja()
    Hoja1R1.x = 1.4319
    Hoja1R1.y = 2.2
    Hoja1R1.z = 2.4454 + 0.1
    Hoja1R1.c = -8
    Hoja1R1.Vista = "Hoja3_270.jpg"
    Hoja1R1.Graficar()
    
    # Objeto Hoja 2
    Hoja2R1 = Hoja()
    Hoja2R1.x = 2
    Hoja2R1.y = 0.1260
    Hoja2R1.z = 2.2709 + 0.1
    Hoja2R1.c = -8
    Hoja2R1.Vista = "Hoja3_45.jpg"
    Hoja2R1.Graficar()
    
    # Objeto Hoja 3
    Hoja3R1 = Hoja()
    Hoja3R1.x = 3.7
    Hoja3R1.y = 2.26
    Hoja3R1.z = 2.0964 + 0.1
    Hoja3R1.c = -8
    Hoja3R1.Vista = "Hoja3_315.jpg"
    Hoja3R1.Graficar()

if Rama2 == True:
        
    # Objeto Hoja 1
    Hoja1R2 = Hoja()
    Hoja1R2.x = -1.3719
    Hoja1R2.y = 0.7
    Hoja1R2.z = 2.4454
    Hoja1R2.c = -8
    Hoja1R2.Vista = "Hoja3_225.jpg"
    Hoja1R2.Graficar()
    
    # Objeto Hoja 2
    Hoja2R2 = Hoja()
    Hoja2R2.x = -1.47
    Hoja2R2.y = -1.6060
    Hoja2R2.z = 2.2709
    Hoja2R2.c = -8
    Hoja2R2.Vista = "Hoja3_90.jpg"
    Hoja2R2.Graficar()
    
    # Objeto Hoja 3
    Hoja3R2 = Hoja()
    Hoja3R2.x = -3.97
    Hoja3R2.y = 0.4
    Hoja3R2.z = 2.0964
    Hoja3R2.c = -8
    Hoja3R2.Vista = "Hoja3_225.jpg"
    Hoja3R2.Graficar()

if Rama3 == True:
        
    # Objeto Hoja 1
    Hoja1R3 = Hoja()
    Hoja1R3.x = -1.8
    Hoja1R3.y = 1.5
    Hoja1R3.z = 5.0554
    Hoja1R3.c = -8
    Hoja1R3.Vista = "Hoja3_180.jpg"
    Hoja1R3.Graficar()
    
    # Objeto Hoja 2
    Hoja2R3 = Hoja()
    Hoja2R3.x = 0.2
    Hoja2R3.y = 3
    Hoja2R3.z = 4.8809
    Hoja2R3.c = -8
    Hoja2R3.Vista = "Hoja3_315.jpg"
    Hoja2R3.Graficar()
    
    # Objeto Hoja 3
    Hoja3R3 = Hoja()
    Hoja3R3.x = -1.87
    Hoja3R3.y = 4.4
    Hoja3R3.z = 4.7064
    Hoja3R3.c = -8
    Hoja3R3.Vista = "Hoja3_225.jpg"
    Hoja3R3.Graficar()

if Rama4 == True:
        
    # Objeto Hoja 1
    Hoja1R4 = Hoja()
    Hoja1R4.x = 1.63
    Hoja1R4.y = 0.0980
    Hoja1R4.z = 5.0554
    Hoja1R4.c = -8
    Hoja1R4.Vista = "Hoja3_0.jpg"
    Hoja1R4.Graficar()
    
    # Objeto Hoja 2
    Hoja2R4 = Hoja()
    Hoja2R4.x = 0
    Hoja2R4.y = -1.5
    Hoja2R4.z = 4.8809
    Hoja2R4.c = -8
    Hoja2R4.Vista = "Hoja3_135.jpg"
    Hoja2R4.Graficar()
    
    # Objeto Hoja 3
    Hoja3R4 = Hoja()
    Hoja3R4.x = 2.13
    Hoja3R4.y = -2.8
    Hoja3R4.z = 4.7064
    Hoja3R4.c = -8
    Hoja3R4.Vista = "Hoja3_45.jpg"
    Hoja3R4.Graficar()

if Rama5 == True:
        
    # Objeto Hoja 1
    Hoja1R5 = Hoja()
    Hoja1R5.x = 0.85
    Hoja1R5.y = -0.95
    Hoja1R5.z = 7.6754 + 0.2
    Hoja1R5.c = -8
    Hoja1R5.Vista = "Hoja3_90.jpg"
    Hoja1R5.Graficar()
    
    # Objeto Hoja 2
    Hoja2R5 = Hoja()
    Hoja2R5.x = 2.7
    Hoja2R5.y = 0.7
    Hoja2R5.z = 7.5009 + 0.3
    Hoja2R5.c = -8
    Hoja2R5.Vista = "Hoja3_315.jpg"
    Hoja2R5.Graficar()

if Rama6 == True:
        
    # Objeto Hoja 1
    Hoja1R6 = Hoja()
    Hoja1R6.x = -0.1119
    Hoja1R6.y = 2.5
    Hoja1R6.z = 7.6754 + 0.2
    Hoja1R6.c = -8
    Hoja1R6.Vista = "Hoja3_270.jpg"
    Hoja1R6.Graficar()
    
    # Objeto Hoja 2
    Hoja2R6 = Hoja()
    Hoja2R6.x = -1.21
    Hoja2R6.y = 0.4
    Hoja2R6.z = 7.5009 + 0.2
    Hoja2R6.c = -8
    Hoja2R6.Vista = "Hoja3_135.jpg"
    Hoja2R6.Graficar()
    
if Rama7 == True:
        
    # Objeto Hoja 1
    Hoja1R7 = Hoja()
    Hoja1R7.x = 1.8826
    Hoja1R7.y = 0.5
    Hoja1R7.z = 10.3391 + 0.2
    Hoja1R7.c = -8
    Hoja1R7.Vista = "Hoja3_45.jpg"
    Hoja1R7.Graficar()
    
if Rama8 == True:
        
    # Objeto Hoja 1
    Hoja1R8 = Hoja()
    Hoja1R8.x = -1
    Hoja1R8.y = 1
    Hoja1R8.z = 10.3391
    Hoja1R8.c = -8
    Hoja1R8.Vista = "Hoja3_225.jpg"
    Hoja1R8.Graficar()
    
    
    

# Propiedades de la gráfica
Rama.set_title("Solar Tree Structure", fontsize = 14, fontweight = "bold")
Rama.set_xlabel('X Axis',color="black")
Rama.set_ylabel('Y Axis',color="blue")
Rama.set_zlabel('Z Axis',color="red")
Rama.set_xlim(-10,10)
Rama.set_ylim(-10,10)
Rama.set_zlim(0,10)
Rama.grid(False)

plt.savefig('2.png', dpi=1000)

