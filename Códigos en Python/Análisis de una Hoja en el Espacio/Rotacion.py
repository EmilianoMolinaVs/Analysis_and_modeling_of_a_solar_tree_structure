# Código para generar una hoja rotada mediante una función de procesamiento de
# imágenes. Permite rotar en cualquier ángulo. 


# Definición de la función del paraboloide
def Paraboloide(X, Y, c):
    return (X**2 + Y**2)/c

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


import cv2 
import matplotlib.pyplot as plt
import numpy as np

angulo = 70

# Lectura de imagen y procesamiento en escala de grises
image=cv2.imread("Hoja.jpg", 0) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 

# Binarización de la imagen      
_, img0 = cv2.threshold(image, 225, 1, cv2.THRESH_BINARY_INV)

img = rotate_image(img0, angulo)

# Definir límites de las variables X y Y
filas,columnas = img.shape
limiteMinX = -1
limiteMaxX = 1
limiteMinY = -1
limiteMaxY = 1

Pos_Z = 0

# Crear malla de superficie
X = np.linspace(limiteMinX,limiteMaxX,columnas) #puntos columnas
Y = np.linspace(limiteMinY,limiteMaxY,filas) #puntos filas
X,Y = np.meshgrid(X,Y)

A = img*X
B = img*Y
Z = Paraboloide(A, B, -3)

# Traslación de la hoja en el espacio
for i in range(len(A)):
    for j in range(len(A[i])):
            A[i][j] += 1
            
for i in range(len(B)):
    for j in range(len(B[i])):
            B[i][j] += 1
            
for i in range(len(Z)):
    for j in range(len(Z[i])):
            Z[i][j] += Pos_Z




# Creación del objeto para la gráfica
fig = plt.figure()
GraficaHoja = fig.add_subplot(111, projection='3d')

GraficaHoja.plot_surface(A, B, Z, alpha=0.6, color = "#af7ac5")

GraficaHoja.set_title("Rotación de la hoja", fontsize=14, fontweight="bold")
GraficaHoja.set_xlabel('Eje X')
GraficaHoja.set_ylabel('Eje Y', color="blue")
GraficaHoja.set_zlabel('Eje Z', color="red")
GraficaHoja.set_xlim([-3,3])
GraficaHoja.set_ylim([-3,3])
GraficaHoja.set_zlim([-3,3])

#GraficaHoja.text(2, 3, 4, 'Punto A', fontsize=12, color='red')
fig.text(0.5, 0.05, 'Ángulo de rotación: ' + str(angulo) + "°", ha='center', va='top', fontsize = 12, color='purple')




'''
# --- ---- ----- ---- Código para guardar los datos
import pickle

# Supongamos que `datos` es la variable que contiene tus datos calculados
datos = {'x': A, 'y': B, 'z': Z}  # por ejemplo, si usas una malla

# Guardar los datos en un archivo
with open('datos_superficie.pkl', 'wb') as archivo:
    pickle.dump(datos, archivo)
'''
