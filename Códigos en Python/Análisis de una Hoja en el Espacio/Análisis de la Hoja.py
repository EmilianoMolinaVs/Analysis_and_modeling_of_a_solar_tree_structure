# Este código realiza el análisis del ángulo de incidencia sobre una hoja
# ubicada en cualquier posición del espacio. Genera un excel con los datos. 


#----               ÁNGULO DE INCIDENCIA CON LA SUPERFICIE

def CalculaAngulo(Origen, xf, yf, zf, DatosHoja, Hoja, Parametros):
    
    hoja.cell(row = fila_excel, column = 1, value = contador_excel)
    
    #Parametros = [filas, columnas, ZZ, limiteMaxX, limiteMaxY]
    filas = Parametros[0]
    columnas = Parametros[1]
 #   Z = Parametros[2]
 #   limiteMaxX = Parametros[3] 
 #   limiteMaxY = Parametros[4] 
    
    #DatosHoja(PosicionX, PosicionY, PosicionZ, Curvatura, Dimension)
    Xi = DatosHoja[0]
    Yi = DatosHoja[1]
    Zi = DatosHoja[2]
    C = DatosHoja[3]
    dimension = DatosHoja[4]
    
    #----  Vector dirección tangencial
    #      v = Vector_Origen - Vector_Fin

    Vector_Origen = Origen[:3]
    Vector_Fin = [xf, yf, zf]
    
    #print("Los vectores 'coordenada' son:")
    #print(f"Origen: {Vector_Origen}")
    #print(f"Final: {Vector_Fin}")
    #print("")
    
    v = [Vector_Fin[i] - Vector_Origen[i] for i in range(len(Vector_Fin))]
    #print(f"El vector dirección 'V' es: {v}")
    #print("")
    
    #----  Ecuaciones paramétricas
    
    # Definir los símbolos y la expresión
    t = symbols('t')
    x = Vector_Origen[0] + t * v[0]
    y = Vector_Origen[1] + t * v[1]
    z = Vector_Origen[2] + t * v[2]
    FormaGeneralParaboloide = z - Zi - ((x - Xi)**2/C) - ((y - Yi)**2/C)

    # Expandir la expresión del lado derecho de la ecuación
    ecuacion = expand(FormaGeneralParaboloide)

    # Simplificar la expresión
    simplified_ec = simplify(ecuacion)

    #print("La expresión simplificada es:")
    #print(simplified_ec)
    
    # Obtener los coeficientes
    coeficientes = np.array([simplified_ec.coeff(t, i) for i in range(simplified_ec.as_poly().degree(), -1, -1)])
    #print("Los coeficientes son:", coeficientes)
    #print(type(coeficientes))
    
    if len(coeficientes) == 3:
        a = float(coeficientes[0])
        b = float(coeficientes[1])
        c = float(coeficientes[2])
    else:
        a = float(0)
        b = float(coeficientes[0])
        c = float(coeficientes[1])  
    
    
    def EcuacionCuadratica(a, b, c):
        # Calcula el discriminante
        discriminant = b**2 - 4*a*c
        
        # Si el discriminante es positivo, hay dos soluciones reales
        if discriminant > 0:
            t1 = (-b + math.sqrt(discriminant)) / (2*a)
            t2 = (-b - math.sqrt(discriminant)) / (2*a)
            return t1, t2
        # Si el discriminante es igual a cero, hay una solución real (doble)
        elif discriminant == 0:
            t = -b / (2*a)
            return t
        # Si el discriminante es negativo, las soluciones son complejas
        else:
            return 0
            '''
            real_part = -b / (2*a)
            imaginary_part = math.sqrt(abs(discriminant)) / (2*a)
            return complex(real_part, imaginary_part), complex(real_part, -imaginary_part)
            '''
    
    if a!=0 and b!=0 and c!=0:
        if b**2 - 4*a*c > 0:
            solucion_t = EcuacionCuadratica(a, b, c)
            #print("Las soluciones son1:", solucion_t) 
            p = min(solucion_t)
            
        else:
            p = EcuacionCuadratica(a, b, c)
            #print("Las soluciones son2:", p) 
                  
    else:
        # Definir la variable simbólica t
        t = sp.symbols('t')
        
        # Definir la ecuación  Ax = C
        ecuacion = sp.Eq(-b*t, c)
        
        # Resolver la ecuación
        p = sp.solve(ecuacion, t)
        p = float(p[0])
        #print("Las soluciones son3:", p) 
    
    
    #Condición para cuando el rayo no corta a la superficie dada la curvatura
    if p == 0 or p>0.99:
        print("El rayo de luz NO incide sobre la superficie")
        
    else:
        p = float(round(p, 4))
        #print(f"El valor de t es: {p}")
        #print("")
        
        x = round(float(Vector_Origen[0] + p * v[0]),3)
        y = round(float(Vector_Origen[1] + p * v[1]),3)
        z = round(float(Vector_Origen[2] + p * v[2]),3)
        
        #print("Coordenadas del punto de intersección")
        #print(f"Coordenada X: {x}")
        #print(f"Coordenada Y: {y}")
        #print(f"Coordenada Z: {z}")
        #print("")
        
        hoja.cell(row = fila_excel, column = 2,value = x)
        hoja.cell(row = fila_excel, column = 3,value = y)
        hoja.cell(row = fila_excel, column = 4,value = z)
        
        
        #Inicio del código. Secciones de la superficie ------------------------
        #Considerando X -> Columnas | Y -> Filas
        
        #mitad_columnas = int(columnas/2)      #Se consideran valores enteros
        #mitad_filas = int(filas/2)            #Se consideran valores enteros

        '''
        nuevo_vector = [map_value(x, (-3, 7), (0, 230)) for x in vector1]
        def map_value(val, src_range, dst_range):
            src_min, src_max = src_range
            dst_min, dst_max = dst_range
            return dst_min + (val - src_min) * (dst_max - dst_min) / (src_max - src_min)
        '''
        
        if x > dimension/2:
            x = dimension/2
        if x < -dimension/2:
            x = -dimension/2
        if y > dimension/2: 
            y = dimension/2
        if y < -dimension/2: 
            y = -dimension/2
        
        #print(f"Valor de X: {x}")
        #print(f"Valor de Y: {y}")
        X_Pixel = int((x - Xi + dimension/2) * columnas / dimension) - 1
        Y_Pixel = int((y - Yi + dimension/2) * filas / dimension) - 1
        
        
        #if x!=0 and y!=0:
        #    X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
        #    Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)
          
        #elif x>0 and y==0:
        #    X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
        #    Y_Pixel = int(mitad_filas - 1)

        #elif x<0 and y==0:
        #    X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
        #    Y_Pixel = int(mitad_filas - 1)
            
        #elif x==0 and y>0:
        #    X_Pixel = int(mitad_columnas - 1)
        #    Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)

        #elif x==0 and y<0:
        #    X_Pixel = int(mitad_columnas - 1)
        #    Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)
            
        #else:
        #    X_Pixel = int(mitad_columnas - 1)
        #    Y_Pixel = int(mitad_filas -1)
    
        #print(f"El valor de X_pixel es: {X_Pixel}")
        #print(f"El valor de Y_pixel es: {Y_Pixel}")
        #print(f"El último valor evaluado de Z es: {Z[Y_Pixel][X_Pixel]:.5f}")
        #print("")
       
        #Fin del código. Secciones de la superficie ---------------------------
        #print(f"El valor de ZZ es: {ZZ[Y_Pixel][X_Pixel]}")       
        if ZZ[Y_Pixel][X_Pixel] != 0:
        
            # Esta sección va dentro del If de Z pixel
            #----  Obtención del gradiente [Derivadas parciales]
            def ParcialX(x):
                return -2*(1/C)*(x-Xi)
            
            def ParcialY(y):
                return -2*(1/C)*(y-Yi)
                
            ParcialZ = 1
            
            n = np.array([ParcialX(x), ParcialY(y), ParcialZ])
            #print(f"El vector normal en el punto es: {n}")
            #print("")
       
            #----  Obtención del ángulo de incidencia
            
            MagnitudV = (v[0]**2 + v[1]**2 + v[2]**2)**0.5
            MagnitudN = (n[0]**2 + n[1]**2 + n[2]**2)**0.5
            ProductoPunto = abs(np.dot(n,v))
            
            theta = math.acos(ProductoPunto/(MagnitudN * MagnitudV)) * (180/math.pi)
            phi = 90 - theta
            print(f"El ángulo respecto al vector normal es: {theta:.2f}º")
            print(f"El ángulo de intersección es: {phi:.2f}º")
            hoja.cell(row = fila_excel, column = 5,value = phi)
            
            
            #----               GRÁFICA RAYO INCIDENTE
            
            #----  Definición de interválos del rayo de luz
            X_Rayo1_Fin = xf
            Y_Rayo1_Fin = yf
            Z_Rayo1_Fin = zf
            #Var = [Punto inicial, Punto final]
            X_Rayo1 = [Origen[0],X_Rayo1_Fin]
            Y_Rayo1 = [Origen[1],Y_Rayo1_Fin]
            Z_Rayo1 = [Origen[2],Z_Rayo1_Fin]
            
            Rama.plot3D(X_Rayo1,Y_Rayo1,Z_Rayo1,color="#F39C12") #Grafica del rayo









# CÓDIGO DE ANÁLISIS
#DatosHoja(PosicionX, PosicionY, PosicionZ, Curvatura, Dimension)

import sympy as sp
from sympy import symbols, simplify, expand
import math
import numpy as np
import openpyxl
#import Funciones
import cv2 
import matplotlib.pyplot as plt
#import openpyxl
#import pandas as pd


PosicionSol = [0, 0, 8]
DatosHoja = [0, 0, 2, -5, 4]
Limites = [-5,5,-5,5,-5,5]
Radio = 1.5
Hoja = "Hoja.jpg"


#-------------------------------------


#Parametros = Funciones.Graficas(Sol, 1.5, DatosHoja1, "Hoja.jpg", Limites)
#def Graficas(PosicionSol, Radio, DatosHoja, Hoja, Limites)


#Límites de las variables X y Y
limiteMinX = Limites[0]
limiteMaxX = Limites[1]
limiteMinY = Limites[2]
limiteMaxY = Limites[3]
limiteMinZ = Limites[4]
limiteMaxZ = Limites[5]

Rama = plt.axes(projection='3d')
Rama.set_title("Modelo de una rama", fontsize = 14, fontweight = "bold")
Rama.set_xlabel('Eje X',color="black")
Rama.set_ylabel('Eje Y',color="blue")
Rama.set_zlabel('Eje Z',color="red")
Rama.set_xlim(limiteMinX, limiteMaxX)
Rama.set_ylim(limiteMinY, limiteMaxY)
Rama.set_zlim(limiteMinZ, limiteMaxZ)

#----  GRÁFICA DEL SOL
#----  Definición de theta, phi y el radio | Coordenadas Esféricas
theta = np.arange(0,2*np.pi,0.01)
sigma = np.arange(0,np.pi,0.01)
theta,phi = np.meshgrid(theta,sigma)    

#----  Ecuaciones de la esfera en coordenadas esféricas
X_Esfera = Radio * np.sin(phi) * np.cos(theta) + PosicionSol[0]
Y_Esfera = Radio * np.sin(phi) * np.sin(theta) + PosicionSol[1]
Z_Esfera = Radio * np.cos(phi) + PosicionSol[2]

#----  Gráfica de la Esfera || Sol
#Rama = plt.axes(projection='3d')
Rama.plot_surface(X_Esfera,Y_Esfera,Z_Esfera,alpha = 0.7,color = "#FFBF00")


#----  GRÁFICA DE LA HOJA
#DatosHoja(PosicionX, PosicionY, PosicionZ, Curvatura, Dimension)
x = DatosHoja[0]
y = DatosHoja[1]
z = DatosHoja[2]
c = DatosHoja[3]
dimension = DatosHoja[4]

img=cv2.imread(Hoja,0) 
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

#Creación de malla
X = np.linspace(-dimension/2, dimension/2, columnas) #puntos columnas
Y = np.linspace(-dimension/2, dimension/2, filas) #puntos filas
X,Y = np.meshgrid(X,Y)

#Función del paraboloide
def Paraboloide(a,b,c):
    return (a**2 + b**2) / c

A = img*X
B = img*Y
Z = Paraboloide(A,B,c)
ZZ = Paraboloide(A,B,c) # Es una copia de la hoja original


for i in range(len(A)):
    for j in range(len(A[i])):
            A[i][j] += x 
            
for i in range(len(B)):
    for j in range(len(B[i])):
            B[i][j] += y
            
for i in range(len(Z)):
    for j in range(len(Z[i])):
            Z[i][j] += z

#Gráfica de la Superficie
Rama.plot_surface(A, B, Z, alpha=0.6, color = "#FA8072")
Parametros = [filas, columnas, Z, limiteMaxX, limiteMaxY]





#Creación de Hoja de Datos en Excel
wb = openpyxl.Workbook()
hoja = wb.active

# Crea la fila del encabezado con los títulos
hoja.append(("Rayo", "Int X", "Int Y",
             "Int Z", "Angulo", "Diferencial A", "Densidad P", "Diferencial P"))



#----  Bosquejo de rayos sobre toda la superficie curva

Muestreo = 0.5
contador_excel = 1
fila_excel = 2
i = -5

while i<=5:
    j = -5
    while j<=5:
        CalculaAngulo(PosicionSol, i, j, -5, DatosHoja, "Hoja.jpg", Parametros)
        print(f"El valor de i es: {i}")
        print(f"El valor de j es: {j}")
        j+=Muestreo
        contador_excel += 1
        fila_excel += 1
    i+=Muestreo

#CalculaAngulo(PosicionSol, 2, 2, -5, DatosHoja, "Hoja.jpg", Parametros)



wb.save('Angulos.xlsx')
#plt.savefig("Gráfica Hoja.png", dpi = 600)












