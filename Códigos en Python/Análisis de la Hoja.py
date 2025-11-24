#                   ANÁLISIS ENERGÉTICO DE LA CELDA SOLAR


import cv2 
import matplotlib.pyplot as plt
import numpy as np
import math
import openpyxl
import pandas as pd
from sympy import symbols, simplify, expand


'''               DECLARACIÓN DE FUNCIONES EMPLEADAS EN EL PROGRAMA
'''

#----               FUNCIÓN PARA CÁLCULO DEL PARABOLOIDE
def Paraboloide(X,Y):
    return (X**2)/Curvatura + (Y**2)/Curvatura

#----               ÁNGULO DE INCIDENCIA CON LA SUPERFICIE

def CalculaAngulo(ii,jj,kk):
    
    hoja.cell(row = fila_excel, column = 1, value = contador_excel)
    
    #----  Vector dirección tangencial
    #       v = Vector_Origen - Vector_Fin
    
    Vector_Origen = [Posicion_Sol[0], Posicion_Sol[1], Posicion_Sol[2]]
    Vector_Fin = [ii,jj,kk]
    
    print("Los vectores 'coordenada' son:")
    print(f"Origen: {Vector_Origen}")
    print(f"Final: {Vector_Fin}")
    print("")
    
    v = []
    v.append(Vector_Fin[0] - Vector_Origen[0])
    v.append(Vector_Fin[1] - Vector_Origen[1])
    v.append(Vector_Fin[2] - Vector_Origen[2])    
    print(f"El vector dirección 'V' es: {v}")
    print("")
    
    #----  Ecuaciones paramétricas
    
    def ValorX(t):
        return Vector_Origen[0] + t * v[0]
    
    def ValorY(t):
        return Vector_Origen[1] + t * v[1]
    
    def ValorZ(t):
        return Vector_Origen[2] + t * v[2]
    
    # Definir los símbolos y la expresión
    t = symbols('t')
    expr = (Vector_Origen[2] + t * v[2]) - d - (Vector_Origen[0] + t * v[0] - a)**2/Curvatura - (Vector_Origen[1] + t * v[1] - b)**2/Curvatura

    # Expandir la expresión del lado derecho de la ecuación
    expanded_expr = expand(expr)

    # Simplificar la expresión
    simplified_expr = simplify(expanded_expr)

    print("La expresión simplificada es:")
    print(simplified_expr)
    
    # Obtener los coeficientes
    coefficients = [simplified_expr.coeff(t, i) for i in range(simplified_expr.as_poly().degree(), -1, -1)]
    
    print("Los coeficientes son:", coefficients)
    
    def solve_quadratic(a, b, c):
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
            real_part = -b / (2*a)
            imaginary_part = math.sqrt(abs(discriminant)) / (2*a)
            return complex(real_part, imaginary_part), complex(real_part, -imaginary_part)
    

    t1,t2 = solve_quadratic(coefficients[0], coefficients[1], coefficients[2])
    print("Las soluciones son:", t1) 
    print("Las soluciones son:", t2) 
    
    if t1 < 1 and t2 > 1:
        t = t1
        
    elif t2 < 1 and t1 > 1:
        t = t2
        
    else:
        t = 0
    
    
    #Condición para cuando el rayo no corta a la superficie dada la curvatura
    if t > 0.9999:
        #print("El rayo de luz NO incide sobre la superficie")
        hoja.cell(row = fila_excel, column = 2, value = "No incide")
        hoja.cell(row = fila_excel, column = 3, value = "-")
        hoja.cell(row = fila_excel, column = 4, value = "-")
        hoja.cell(row = fila_excel, column = 5,value = "-")
        
    else:
        #print(f"El valor de t es: {t:.4f}")
        #print("")
        
        x = round(ValorX(t),4)
        y = round(ValorY(t),4)
        z = round(ValorZ(t),4)
        
        #print("Coordenadas del punto de intersección")
        #print(f"Coordenada X: {x:.3f}")
        #print(f"Coordenada Y: {y:.3f}")
        #print(f"Coordenada Z: {z:.3f}")
        #print("")
        
        #hoja.cell(row = fila_excel, column = 2,value = x)
        #hoja.cell(row = fila_excel, column = 3,value = y)
        #hoja.cell(row = fila_excel, column = 4,value = z)
        
        
        #Inicio del código. Secciones de la superficie ------------------------
        #Considerando X -> Columnas | Y -> Filas
         
        mitad_columnas = columnas/2      #Se consideran valores enteros
        mitad_filas = filas/2            #Se consideran valores enteros
        
        if x!=0 and y!=0:
            X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
            Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)
            
        elif x>0 and y==0:
            X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
            Y_Pixel = int(mitad_filas - 1)

        elif x<0 and y==0:
            X_Pixel = round(mitad_columnas + x*mitad_columnas/limiteMaxX - 1)
            Y_Pixel = int(mitad_filas - 1)
            
        elif x==0 and y>0:
            X_Pixel = int(mitad_columnas - 1)
            Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)

        elif x==0 and y<0:
            X_Pixel = int(mitad_columnas - 1)
            Y_Pixel = round(mitad_filas + y*mitad_filas/limiteMaxY - 1)
            
        else:
            X_Pixel = int(mitad_columnas - 1)
            Y_Pixel = int(mitad_filas -1)
    
        #print(f"El valor de X_pixel es: {X_Pixel}")
        #print(f"El valor de Y_pixel es: {Y_Pixel}")
        #print(f"El último valor evaluado de Z es: {Z[Y_Pixel][X_Pixel]:.5f}")
        #print("")

        #Fin del código. Secciones de la superficie ---------------------------
        
        if Z[Y_Pixel][X_Pixel] != 0:
            
            #----  Obtención del gradiente [Derivadas parciales]
            def ParcialX(x):
                return -2*(1/Curvatura)*(x-a)
            
            def ParcialY(y):
                return -2*(1/Curvatura)*(y-b)
                
            ParcialZ = 1
            
            n = np.array([ParcialX(x),ParcialY(y),ParcialZ])
            print(f"El vector normal en el punto es: {n}")
            #print("")
            
            #----  Obtención del ángulo de intersección
            
            MagnitudV = (v[0]**2 + v[1]**2 + v[2]**2)**0.5
            MagnitudN = (n[0]**2 + n[1]**2 + n[2]**2)**0.5
            ProductoPunto = np.dot(n,v)
            
            
            phi = math.acos(ProductoPunto/(MagnitudN * MagnitudV))
            phi = phi * 180/math.pi
            betha = 90 - phi
            print(f"El ángulo respecto al vector normal es: {phi:.2f}º")
            print(f"El ángulo de intersección es: {betha:.2f}º")
            #hoja.cell(row = fila_excel, column = 5,value = betha)
            
     
            #----               GRÁFICA RAYO INCIDENTE 1
            
            #----  Definición de interválos del rayo de luz
            X_Rayo1_Fin = ii
            Y_Rayo1_Fin = jj
            Z_Rayo1_Fin = kk
            #Var = [Punto inicial, Punto final]
            X_Rayo1 = [Posicion_Sol[0],X_Rayo1_Fin]
            Y_Rayo1 = [Posicion_Sol[1],Y_Rayo1_Fin]
            Z_Rayo1 = [Posicion_Sol[2],Z_Rayo1_Fin]
            
            Grafica.plot3D(X_Rayo1,Y_Rayo1,Z_Rayo1,color="#F39C12") #Grafica del rayo

            
            '''
            #----               GRÁFICA PUNTO DE INCIDENCIA
            #----  Definición de interválos de theta, phi y el radio
            radio = Extension/130
            theta = np.arange(0,2*np.pi,0.01)
            sigma = np.arange(0,np.pi,0.01)
            theta,phi = np.meshgrid(theta,sigma)              #Malla para gráfica 3D
            
            #----  Ecuaciones de la esfera en coordenadas esféricas    
            X_Punto = radio * np.sin(phi) * np.cos(theta) + x
            Y_Punto = radio * np.sin(phi) * np.sin(theta) + y
            Z_Punto = radio * np.cos(phi) + z
            
            #----  Gráfica del punto
            Grafica.plot_surface(X_Punto,Y_Punto,Z_Punto,alpha = 1,color = "#F55050")
            '''
          
        else:
            hoja.cell(row = fila_excel, column = 5,value = 0)
            
            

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



#                             CÓDIGO PRINCIPAL

#----               PARÁMETROS DE CONTROL DEL PROGRAMA

'''
1. Muestreo de la zona de trabajo para los rayos
2. Dimensiones de la hoja en el plano XY
3. Curvatura de la hoja
4. Posición del Sol en coordenadas (x,y,z)
'''

Muestreo = 0.1
Extension = 20
Curvatura = -25
Posicion_Sol = [5,3,10]

a = 5
b = 3
d = 3






#----               CREACIÓN DEL CUADERNO DE TRABAJO EXCEL
wb = openpyxl.Workbook()
hoja = wb.active

# Crea la fila del encabezado con los títulos
hoja.append(('RAYO', 'INTERSECCIÓN EN X', 'INTERSECCIÓN EN Y',
             'INTERSECCIÓN EN Z','ÁNGULO'))

#----               PROCESAMIENTO DE LA IMÁGEN [HOJA]

#---- Lectura de la imágen y conversión a escala de grises

img=cv2.imread("Hoja2.jpg",0) 
cv2.waitKey(0) 
cv2.destroyAllWindows()                         

#---- Conversión de la matriz imagen a 1´s y 0´s

for i in range(len(img)):
    for j in range(len(img[i])):
        f = img[i][j]
        if f > 225:
            img[i][j] = 0
        else:
            img[i][j] = 1       
            
            
#----               GRÁFICA DEL PARABOLÓIDE [HOJA]
            
#---- Obtención de pixeles por filas y columnas de la imágen
filas,columnas = img.shape                  
#print(f"El numero de columnas de la imagen es: {columnas}")
#print(f"El numero de filas es: {filas}")
figura = plt.figure()
Grafica = plt.axes(projection = "3d")



#Se definen los límites de la malla de graficación con base en la dimensión
#especificada para la hoja

limiteMinX = - Extension/2
limiteMaxX = Extension/2
limiteMinY = - Extension/2
limiteMaxY = Extension/2
limiteMinZ = - Extension/2
limiteMaxZ = Extension/2



#----  Malla de puntos para las variables X || Y
#----  Variable = np.linspace(lim_inf, lim_sup, No.puntos)

X = np.linspace(limiteMinX,limiteMaxX,columnas) #Puntos de columnas
Y = np.linspace(limiteMinY,limiteMaxY,filas)    #Puntos de filas
X,Y = np.meshgrid(X,Y)                          #Malla

A = img*X                                       #A = X[0,1]
B = img*Y                                       #B = Y[0,1]

#----  Definición de la función del parabolóide
#a= -3                                          #a = Curvatura en 
#b= -3                                          #b = Curvatura en Y
Z = Paraboloide(A,B)                            #Evaluando en la función

#----  Gráfica del parabolóide || Hoja de árbol
Grafica.plot_surface(A,B,Z, color = "#FA8072", alpha = 0.5)



#----                      GRÁFICA SOL
#----  Definición de theta, phi y el radio | Coordenadas Esféricas
radio = 0.1
theta = np.arange(0,2*np.pi,0.01)
sigma = np.arange(0,np.pi,0.01)
theta,phi = np.meshgrid(theta,sigma)              #Malla para gráfica 3D

#----  Ecuaciones de la esfera en coordenadas esféricas
X_Esfera = radio * np.sin(phi) * np.cos(theta) + Posicion_Sol[0]
Y_Esfera = radio * np.sin(phi) * np.sin(theta) + Posicion_Sol[1]
Z_Esfera = radio * np.cos(phi) + Posicion_Sol[2]

#----  Gráfica de la Esfera || Sol
Grafica.plot_surface(X_Esfera,Y_Esfera,Z_Esfera,alpha = 0.7,color = "#FFBF00")



#----  Bosquejo de rayos sobre toda la superficie curva

contador_excel = 1
fila_excel = 2
i = limiteMinX

CalculaAngulo(5,3,-2)   

'''
while i<=limiteMaxX:
    j = limiteMinY
    while j<=limiteMaxY:
        CalculaAngulo(i,j,limiteMinZ)
        j+=Muestreo
        contador_excel += 1
        fila_excel += 1
    i+=Muestreo
    
'''

wb.save('Ángulos.xlsx')
plt.savefig("Gráfica Hoja.png", dpi = 600)


archivo_excel = pd.read_excel('Ángulos.xlsx')
values = archivo_excel['ÁNGULO'].values
matriz = np.array(values)
longitud = len(matriz)
longitud = int(math.sqrt(longitud))
valores = []
k = 0

for i in range(longitud):
    valores.append([])
    for j in range(longitud):
        valores[i].append(values[k])
        k+=1

matriz = np.array(valores).reshape(longitud,longitud)

np.random.seed(2)

# Datos
data = matriz

i = limiteMinX

xlabs = []
ylabs = []

'''
while i<= limiteMaxX:
    xlabs.append(i)
    ylabs.append(i)
    i+=Muestreo
  '''  
    
# Mapa de calor
fig, ax = plt.subplots()

heatmap(data, row_labels = xlabs, col_labels = ylabs,
       ax = ax, cmap = "PuRd", cbarlabel = "Angle")
plt.savefig("Calor.png", dpi = 600)




#----               CONFIGURACIÓN VENTANA DE GRAFICACIÓN

Grafica.set_title("Modelado de una hoja", fontsize = 14, fontweight = "bold")
Grafica.set_xlabel('Eje X',color="black")
Grafica.set_ylabel('Eje Y',color="blue")
Grafica.set_zlabel('Eje Z',color="red")
Grafica.set_xlim([limiteMinX,limiteMaxX])
Grafica.set_ylim([limiteMinY,limiteMaxY])
Grafica.set_zlim([limiteMinZ,limiteMaxZ])
plt.show()



