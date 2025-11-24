import cv2 
import matplotlib.pyplot as plt
#from mpl_toolkits.mplot3d import Axes3D
import numpy as np


#Lectura de imagen y procesamiento en escala de grises

img=cv2.imread("Hoja3_0.jpg",0) 
#cv2.imshow('imagen',img) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 


#Conversión de la matriz a 1 y 0
for i in range(len(img)):
    for j in range(len(img[i])):
        f = img[i][j]
        if f>225:
            img[i][j] = 0
        else:
            img[i][j] = 1       
            
#print(img)
filas,columnas = img.shape
print(f"El numero de columnas de la imagen es: {columnas}")
print(f"El numero de filas es: {filas}")


figura = plt.figure()
#ejes = Axes3D(figura)
ejes = plt.axes(projection="3d")

#Definición de la función del paraboloide
def f(X,Y):
    return (((X**2)/-30)+((Y**2)/-30))

#Definir límites de las variables X y Y
limiteMinX = -10
limiteMaxX = 10
limiteMinY = -10
limiteMaxY = 10

#Crear puntos para las variables
X = np.linspace(limiteMinX,limiteMaxX,columnas) #puntos columnas
Y = np.linspace(limiteMinY,limiteMaxY,filas) #puntos filas

#Crear Malla
X,Y = np.meshgrid(X,Y)

A = img*X
B = img*Y


#Definir Z
Z = f(A,B)


#Superficie
ejes.plot_surface(A,B,Z,alpha=0.6,color = "#FA8072")




#ejes.set_title("Modelado de una hoja",fontsize=14,fontweight="bold")
#ejes.set_facecolor("m")
ejes.set_xlabel('Eje X')
ejes.set_ylabel('Eje Y',color="blue")
ejes.set_zlabel('Eje Z',color="red")
ejes.set_xlim([limiteMinX,limiteMaxX])
ejes.set_ylim([limiteMinY,limiteMaxY])
ejes.set_zlim([-10,10])


plt.show()


'''Links de referencia
https://aprendeconalf.es/docencia/python/manual/matplotlib/
https://pythondiario.com/2018/08/graficos-en-tercera-dimension-3d-con.html
https://www.delftstack.com/es/howto/matplotlib/matplotlib-3d-projection/
https://www.youtube.com/watch?v=m7bJbZeggTw
https://www.delftstack.com/es/howto/matplotlib/how-to-set-limit-for-axes-in-matplotlib/

https://www.snakify.org/es/lessons/two_dimensional_lists_arrays/
https://www.cartagena99.com/recursos/alumnos/apuntes/introduccion%20matrices.pdf
https://omes-va.com/leerimagen/
https://programarfacil.com/blog/vision-artificial/detector-de-bordes-canny-opencv/

#Imagenes de hojas
https://co.pinterest.com/pin/519110294559956749/








'''