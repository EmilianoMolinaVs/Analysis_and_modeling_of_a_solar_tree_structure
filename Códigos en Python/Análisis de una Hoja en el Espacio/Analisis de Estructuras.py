# Copia de Seguridad de 'Analisis de Estructura' antes de incluir el codigo de
# calculo de angulo de incidencia 

import cv2 
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import math
import sympy as sp
from sympy import symbols, simplify, expand
import openpyxl
import Funciones

# Clase Hoja. Métodos para creación de hojas

class Hoja: 
    
    # ---- Atributos de la Hoja
    Imagen = ''
    Angulo = ''
    Datos = []
    Nombre = ''
    
    # ---- Método para Graficar la Hoja
    def Graficar(self):
        
        global Z, filas, columnas, area
        
        # Lectura de la imagen en escala de grises
        img0=cv2.imread(self.Imagen, 0) 
        cv2.waitKey(0) 
        cv2.destroyAllWindows() 
        
        # Binarización de la imagen      
        _, img1 = cv2.threshold(img0, 225, 1, cv2.THRESH_BINARY_INV)
        
        # Recorte de la imagen
        img2 = Funciones.cut_img(img1)
        
        # Cálculo del área
        area = Funciones.get_area(img2, self.Datos[4])
        print(f"Area de la hoja: {area}")
        
        # Rotación de la imagen
        img4 = Funciones.rotate_image(img1, self.Angulo) 
        
        # Recorte de la imagen
        img = Funciones.cut_img(img4)
        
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
        Z = Funciones.Paraboloide(A, B, self.Datos[3])
        ZZ = Z.copy()
        
        # Convierte la matriz a un DataFrame de pandas
        #df = pd.DataFrame(Z)

        # Guarda el DataFrame en un archivo de Excel
        #df.to_excel(str(self.Nombre) + ".xlsx", index=False, header=False)
        
        for i in range(len(A)):
            for j in range(len(A[i])):
                    A[i][j] += self.Datos[0] 
                    
        for i in range(len(B)):
            for j in range(len(B[i])):
                    B[i][j] += self.Datos[1]
                    
        for i in range(len(Z)):
            for j in range(len(Z[i])):
                    ZZ[i][j] += self.Datos[2]
        
        #Gráfica de la Superficie
        # Rama.plot_surface(A, B, ZZ, alpha=0.6, color = "#FA8072") 
        Rama.plot_surface(A, B, ZZ, alpha=0.6, color=plt.cm.viridis(0.5))
        
        Rama.text(self.Datos[0], self.Datos[1], self.Datos[2] + 1, self.Nombre, color = 'red')
        
        plt.savefig("MapasCalor\Espacio.jpg", dpi = 800)
        
        
    
    #---- Método para el Análisis de la hoja
    def CalculaAngulo(self, Origen, xf, yf, zf, DatosHoja):
        
        hoja.cell(row = fila_excel, column = 1, value = contador_excel)
        
        # DatosHoja(OrigenX, OrigenY, OrigenZ, Curvatura, Dimension)
        Xi = DatosHoja[0]
        Yi = DatosHoja[1]
        Zi = DatosHoja[2]
        C = DatosHoja[3]
        dimension = DatosHoja[4]
        
        #----  Vector en dirección tangencial
        #      v = Vector_Origen - Vector_Fin
        Vector_Origen = Origen[:3]
        Vector_Fin = [xf, yf, zf]
        v = [Vector_Fin[i] - Vector_Origen[i] for i in range(len(Vector_Fin))]

        #----  Ecuaciones paramétricas
        t = symbols('t')
        x = Vector_Origen[0] + t * v[0]
        y = Vector_Origen[1] + t * v[1]
        z = Vector_Origen[2] + t * v[2]
        FormaGeneral = z - Zi - ((x - Xi)**2/C) - ((y - Yi)**2/C)

        # Expandir la expresión del lado derecho de la ecuación
        ecuacion = expand(FormaGeneral)

        # Simplificar la expresión
        simplif_ec = simplify(ecuacion)

        # Obtener los coeficientes
        coeficientes = np.array([simplif_ec.coeff(t, i) for i in range(simplif_ec.as_poly().degree(), -1, -1)])
        
        if len(coeficientes) == 3:      # Solución de Ecuación Cuadrática
            a = float(coeficientes[0])
            b = float(coeficientes[1])
            c = float(coeficientes[2])

            # Resolver la ecuación
            p = Funciones.EcuacionCuadratica(a, b, c)
            
        else:                           # Solución de Ecuación Lineal
            a = float(0)
            b = float(coeficientes[0])
            c = float(coeficientes[1])  
        
            # Definir la variable simbólica t
            t = sp.symbols('t')
            
            # Definir la ecuación  Bx + C = 0
            ecuacion = sp.Eq(-b*t, c)
            
            # Resolver la ecuación
            p = sp.solve(ecuacion, t)
            p = float(p[0])
        
        
        #Condición para cuando el rayo no corta a la superficie dada la curvatura
        if p == 0 or p>0.99:
            print("El rayo de luz NO incide sobre la superficie")
            
        else:
            p = float(round(p, 4))
            
            x = round(float(Vector_Origen[0] + p * v[0]),3)
            y = round(float(Vector_Origen[1] + p * v[1]),3)
            z = round(float(Vector_Origen[2] + p * v[2]),3)

            hoja.cell(row = fila_excel, column = 2,value = x)
            hoja.cell(row = fila_excel, column = 3,value = y)
            hoja.cell(row = fila_excel, column = 4,value = z)
            
            
            # Inicio del código. Secciones de la superficie ------------------------
            # Considerando X -> Columnas | Y -> Filas

            '''
            if x > dimension/2:   x = dimension/2
            if x < - dimension/2: x = -dimension/2
            if y > dimension/2:   y = dimension/2
            if y < - dimension/2: y = -dimension/2
            
            X_Pixel = int((x - Xi + dimension/2) * columnas / dimension) - 1
            Y_Pixel = int((y - Yi + dimension/2) * filas / dimension) - 1
            '''

            
            x_min = DatosHoja[0] - dimension/2
            x_max = DatosHoja[0] + dimension/2

            y_min = DatosHoja[1] - dimension/2
            y_max = DatosHoja[1] + dimension/2

            X_Pixel = int((x - x_min) * (columnas / (x_max - x_min)))
            Y_Pixel = int((y - y_min) * (filas / (y_max - y_min)))
            
            X_Pixel = max(0, min(X_Pixel, columnas - 1))
            Y_Pixel = max(0, min(Y_Pixel, filas - 1))
            
           
            # Fin del código. Secciones de la superficie ---------------------------
                
            if Z[Y_Pixel][X_Pixel] != 0: # Meter la tabla Z del paraboloide original
    
                print("Se va a calcular angulo")
    
                #----  Obtención del gradiente. Derivadas parciales
                def ParcialX(x):
                    return -2*(1/C)*(x - Xi)
                
                def ParcialY(y):
                    return -2*(1/C)*(y - Yi)
                
                # Vector normal en el punto de intersección
                n = np.array([ParcialX(x), ParcialY(y), 1])
    
                #----  Obtención del ángulo de incidencia
                MagnitudV = (v[0]**2 + v[1]**2 + v[2]**2)**0.5
                MagnitudN = (n[0]**2 + n[1]**2 + n[2]**2)**0.5
                ProductoPunto = abs(np.dot(n,v))
                
                theta = math.acos(ProductoPunto/(MagnitudN * MagnitudV)) * (180/math.pi)
                phi = 90 - theta
                print(f"El ángulo respecto al vector normal es: {theta:.2f}º")
                print(f"El ángulo de intersección es: {phi:.2f}º")
                
                gamma = phi * math.pi/180
                #print(f"El ángulo respecto al vector normal es: {phi:.2f}º")
                #print(f"El ángulo de intersección es: {betha:.2f}º")
                dA = Muestreo**2
                densidad_p = Potencia_Entrada * math.sin(gamma)
                diferencial_p = densidad_p * dA

                hoja.cell(row = fila_excel, column = 5, value = phi)
                hoja.cell(row = fila_excel, column = 6, value = dA)
                hoja.cell(row = fila_excel, column = 7, value = densidad_p)
                hoja.cell(row = fila_excel, column = 8, value = diferencial_p)
                

    #---- Método para Ejecutar el Analisis
    def Analisis_Eficiencia(self, V_min, V_max, Muestreo):
        
        global fila_excel, contador_excel, wb, hoja, path
        
        #Creación de Hoja de Datos en Excel
        wb = openpyxl.Workbook()
        hoja = wb.active

        # Crea la fila del encabezado con los títulos
        hoja.append(("Rayo", "Int X", "Int Y",
                     "Int Z", "Angulo", "Diferencial A", "Densidad P", "Diferencial P"))

        contador_excel = 1
        fila_excel = 2
        k = 4 # Plano sobre el que inciden los rayos (Modificar)
        
        i = V_min
        while i <= V_max:
            j = V_min
            while j <= V_max:
                self.CalculaAngulo(Posicion_Sol, i, j, k, self.Datos)
                j += Muestreo
                # print(f"Valor de j: {j}")
                print(f"Valor de i: {i}")
                fila_excel += 1
                contador_excel += 1
            i += Muestreo
            
        print("\n")
        print("El programa terminó de calcular c:")
        path = 'DatosHojas\Hoja' + self.Nombre + '.xlsx'
        wb.save(path)
        
        Suma_dA = Funciones.Suma_Columna(path, "F")
        Suma_dP = Funciones.Suma_Columna(path, "H")
        Potencia = Suma_dP / Suma_dA * Eficiencia * area
        print(f"La potencia de la hoja es: {Potencia}")
        
        return path, Potencia
        
        
        
    def MapaCalor(self, Archivo):

        archivo_excel = pd.read_excel(Archivo)
        values = archivo_excel["Angulo"].values
        #values = archivo_excel['ANGULO'].values
        #values = archivo_excel['Densidad Potencia'].values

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
        limiteMinX = -10

        i = limiteMinX

        xlabs = []
        ylabs = []

        # Mapa de calor
        fig2, ax = plt.subplots()
               
        #heatmap(data, row_labels = xlabs, col_labels = ylabs,
        #       ax = ax, cmap = "PuRd", cbarlabel = r"Power Density [$W/m^2$]")

        Funciones.heatmap(data, row_labels = xlabs, col_labels = ylabs,
               ax = ax, cmap = "PuRd", cbarlabel = r"Angle")

        fig2.savefig("MapasCalor\Hoja" + self.Nombre + ".jpg", dpi = 800)
    
    
#   -----           -----           -----           -----
# Creación de Ventana de Graficación
fig = plt.figure()
Rama = plt.axes(projection='3d')
Rama.set_title("Solar Tree Structure", fontsize = 14, fontweight = "bold")
Rama.set_xlabel('Eje X',color="black")
Rama.set_ylabel('Eje Y',color="blue")
Rama.set_zlabel('Eje Z',color="red")
Rama.set_xlim(-6, 6)
Rama.set_ylim(-6, 6)
Rama.set_zlim(-1, 11)

fig.text(0.5, 0.03, 'Sun angle: 90 deg', color='blue', fontsize=12, ha='center')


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
    Rama.text(Posicion_Sol[0], Posicion_Sol[1], Posicion_Sol[2] + 3, 
              f'({round(Posicion_Sol[0], 1)}, {Posicion_Sol[1]}, {round(Posicion_Sol[2])})', color='red')
    
#Posiciones del Sol para Analisis

# Posicion_Sol = [10*np.sqrt(3), 0, 10]       # 30°
# Posicion_Sol = [10*np.sqrt(2), 0, 10*np.sqrt(2)]       # 45°
# Posicion_Sol = [10, 0, 10*np.sqrt(3)]       # 60°
Posicion_Sol = [0, 0, 20]                   # 90°


Graph_Sun(Posicion_Sol, 1.5)


#----                      GRÁFICA DE HOJAS
# Construcción de Hojas: Datos[x, y, z, Curvatura, Longitud]

# Datos de Análisis
Muestreo = 0.2
Potencia_Entrada = 1000 #[W/m^2]
Eficiencia = 12/100 #[Eficiencia %]

MuestreoMin = -8
MuestreoMax = 8


# --- Construcción de Palmera
# Hoja 1
Hoja1 = Hoja()
Hoja1.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja1.Datos = [0, -1.2, 5.3, -6, 3]
Hoja1.Angulo = 0
Hoja1.Nombre = "1"
Hoja1.Graficar()
DatosHoja1, Potencia1 = Hoja1.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
Hoja1.MapaCalor(DatosHoja1)

# Hoja 2
Hoja2 = Hoja()
Hoja2.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja2.Datos = [-1.4, 0, 5.3, -6, 3]
Hoja2.Angulo = 90
Hoja2.Nombre = "2"
Hoja2.Graficar()
DatosHoja2, Potencia2 = Hoja2.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
Hoja2.MapaCalor(DatosHoja2)

# Hoja 3
Hoja3 = Hoja()
Hoja3.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja3.Datos = [0, 1.2, 5.3, -6, 3]
Hoja3.Angulo = 180
Hoja3.Nombre = "3"
Hoja3.Graficar()
DatosHoja3, Potencia3 = Hoja3.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
Hoja3.MapaCalor(DatosHoja3)

# Hoja 4
Hoja4 = Hoja()
Hoja4.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja4.Datos = [1.4, 0, 5.3, -6, 3]
Hoja4.Angulo = 270
Hoja4.Nombre = "4"
Hoja4.Graficar()
DatosHoja4, Potencia4 = Hoja4.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
Hoja4.MapaCalor(DatosHoja4)

# Hoja 5
Hoja5 = Hoja()
Hoja5.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja5.Datos = [-1, -0.83, 5.3, -6, 3]
Hoja5.Angulo = 45
Hoja5.Nombre = "5"
Hoja5.Graficar()
DatosHoja5, Potencia5 = Hoja5.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
# Hoja5.MapaCalor(DatosHoja5)

# Hoja 6
Hoja6 = Hoja()
Hoja6.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja6.Datos = [-1, 0.83, 5.3, -6, 3]
Hoja6.Angulo = 135
Hoja6.Nombre = "6"
Hoja6.Graficar()
DatosHoja6, Potencia6 = Hoja6.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
# Hoja6.MapaCalor(DatosHoja6)

# Hoja 7
Hoja7 = Hoja()
Hoja7.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja7.Datos = [1, 0.83, 5.3, -6, 3]
Hoja7.Angulo = 225
Hoja7.Nombre = "7"
Hoja7.Graficar()
DatosHoja7, Potencia7 = Hoja7.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
# Hoja7.MapaCalor(DatosHoja7)

# Hoja 8
Hoja8 = Hoja()
Hoja8.Imagen = "ModelosHojas\Hoja_Palmera1.jpg"
Hoja8.Datos = [1, -0.83, 5.3, -6, 3]
Hoja8.Angulo = 315
Hoja8.Nombre = "8"
Hoja8.Graficar()
DatosHoja8, Potencia8 = Hoja8.Analisis_Eficiencia(MuestreoMin, MuestreoMax, Muestreo)
# Hoja8.MapaCalor(DatosHoja8)


PotenciaTotal = Potencia1 + Potencia2 + Potencia3 + Potencia4 + Potencia5 + Potencia6 + Potencia7 + Potencia8
print("")
print(f"Potencia Total de la Estructura: {PotenciaTotal}")


# --- Fin de la Palmera


extra = False # Graficas Extra Ignorar pq uso Palmera
if extra == True:  
    
    # # Hojas de Prueba
    # Hoja1 = Hoja()
    # Hoja1.Imagen = "ModelosHojas\HojaP.png"
    # Hoja1.Datos = [0, 0,  1, -100, 1]
    # Hoja1.Angulo = 0
    # Hoja1.Nombre = "1"
    # Hoja1.Graficar()
    # DatosHoja1, Potencia1 = Hoja1.Analisis_Eficiencia(-6, 6, Muestreo)
    # Hoja1.MapaCalor(DatosHoja1)
    
    
    '''
    # Hoja 1
    Hoja1 = Hoja()
    Hoja1.Imagen = "ModelosHojas\Hoja.jpg"
    Hoja1.Datos = [2.5, -2.3, 6.2, -5, 4]
    Hoja1.Angulo = 90
    Hoja1.Nombre = "1"
    Area1 = Hoja1.Graficar()
    Datos1 = Hoja1.Analisis_Eficiencia(-9, 9, Muestreo)
    Hoja1.MapaCalor(Datos1)
    
    # Objeto Hoja 2
    Hoja2 = Hoja()
    Hoja2.Imagen = "ModelosHojas\Hoja1.jpg"
    Hoja2.Datos = [-4, -2.6, 5.5, -5, 4]
    Hoja2.Angulo = 15
    Hoja2.Nombre = "2"
    Area2 = Hoja2.Graficar()
    Datos2 = Hoja2.Analisis_Eficiencia(-9, 9, Muestreo)
    Hoja2.MapaCalor(Datos2)
    
    # Objeto Hoja 3
    Hoja3 = Hoja()
    Hoja3.Imagen = "ModelosHojas\Hoja2.jpg"
    Hoja3.Datos = [0, 0.8, 6, -5, 4]
    Hoja3.Angulo = 0
    Hoja3.Nombre = "3"
    Area3 = Hoja3.Graficar()
    Datos3 = Hoja3.Analisis_Eficiencia(-9, 9, Muestreo)
    Hoja3.MapaCalor(Datos3)
    '''