'''

def interseccion_linea_plano(P0, v, plano):
    A, B, C, D = plano  # Coeficientes del plano
    x0, y0, z0 = P0     # Punto inicial de la línea
    vx, vy, vz = v      # Vector dirección de la línea

    # Numerador y denominador para calcular t
    numerador = -(A * x0 + B * y0 + C * z0 + D)
    denominador = A * vx + B * vy + C * vz

    if denominador == 0:
        if numerador == 0:
            return "La línea está contenida en el plano."
        else:
            return "La línea es paralela al plano y no lo intersecta."
    else:
        t = numerador / denominador
        # Punto de intersección
        punto_interseccion = (x0 + t * vx, y0 + t * vy, z0 + t * vz)
        return f"La línea intersecta el plano en el punto {punto_interseccion}."


# Datos del plano: 2x + 3y - z + 4 = 0
plano = (2, 3, -1, 4)

# Línea definida por el punto P0 y el vector dirección v
P0 = (1, 1, 1)
v = (1, 1, 1)

resultado = interseccion_linea_plano(P0, v, plano)
print(resultado)


'''

'''



# -------------------------
import numpy as np

def punto_en_rectangulo(p1, p2, p3, punto_interseccion):
    """
    Verifica si el punto_interseccion está dentro del rectángulo definido por p1, p2, p3 y p4.

    Parámetros:
        p1, p2, p3 : np.array
            Tres vértices del rectángulo en el plano.
        punto_interseccion : np.array
            Punto a verificar.

    Retorna:
        bool : True si el punto está dentro del rectángulo, False en caso contrario.
    """

    # Convertir los puntos a arrays numpy
    p1, p2, p3, punto_interseccion = map(np.array, [p1, p2, p3, punto_interseccion])

    # Calcular el cuarto vértice del rectángulo
    p4 = p3 + (p2 - p1)

    # Definir los vectores del rectángulo
    v1 = p2 - p1  # Vector de p1 a p2
    v2 = p3 - p1  # Vector de p1 a p3

    # Calcular los coeficientes de combinación lineal (barycentric coordinates)
    v_punto = punto_interseccion - p1  # Vector de p1 al punto de intersección

    # Proyectar el punto sobre los vectores base del rectángulo
    alpha = np.dot(v_punto, v1) / np.dot(v1, v1)
    beta = np.dot(v_punto, v2) / np.dot(v2, v2)

    # Verificar si las coordenadas están dentro del rango [0,1]
    return (0 <= alpha <= 1) and (0 <= beta <= 1)

# ======== 📌 EJEMPLO DE USO ==========
p1 = (0, 0, 0)
p2 = (2, 0, 0)
p3 = (0, 2, 0)
punto_interseccion = (2, 2, 0)  # Dentro del rectángulo

print(punto_en_rectangulo(p1, p2, p3, punto_interseccion))  # ✅ True

'''
'''
import numpy as np

def contar_cuadrilateros(largo, ancho, inclinacion, largo_cuad, ancho_cuad, espacio):
    """
    Calcula cuántos cuadriláteros caben en una superficie inclinada.
    
    :param largo: Largo del plano
    :param ancho: Ancho del plano
    :param inclinacion: Ángulo de inclinación del plano en grados
    :param largo_cuad: Largo de cada cuadrilátero
    :param ancho_cuad: Ancho de cada cuadrilátero
    :param espacio: Espacio uniforme entre los cuadriláteros
    :return: Cantidad de cuadriláteros que caben en la superficie
    """
    # Validaciones de entrada
    if any(param <= 0 for param in [largo, ancho, largo_cuad, ancho_cuad]) or espacio < 0:
        raise ValueError("Largo, ancho y dimensiones del cuadrilátero deben ser positivos, y el espacio no puede ser negativo.")
    
    if inclinacion >= 90:
        raise ValueError("La inclinación debe ser menor a 90° para evitar divisiones por cero.")

    # Convertir la inclinación a radianes
    inclinacion_rad = np.radians(inclinacion)
    
    # Ajustar la superficie efectiva en función de la inclinación
    largo_efectivo = largo / np.cos(inclinacion_rad)
    
    # Calcular el número de cuadriláteros que caben en cada dirección
    num_cuadrilateros_largo = int(np.floor(largo_efectivo / (largo_cuad + espacio)))
    num_cuadrilateros_ancho = int(np.floor(ancho / (ancho_cuad + espacio)))
    
    # Número total de cuadriláteros
    total_cuadrilateros = num_cuadrilateros_largo * num_cuadrilateros_ancho
    
    return total_cuadrilateros

# Ejemplo de uso
largo_plano = 10
ancho_plano = 5
inclinacion_plano = 0
largo_cuadrilatero = 1
ancho_cuadrilatero = 1
espaciado = 1

try:
    cantidad = contar_cuadrilateros(largo_plano, ancho_plano, inclinacion_plano, largo_cuadrilatero, ancho_cuadrilatero, espaciado)
    print(f"Cantidad de cuadriláteros en el plano: {cantidad}")
except ValueError as e:
    print(f"Error: {e}")



'''
'''
def contar_iteraciones(limite, A, B):
    """
    Cuenta cuántas veces cabe A en el límite, sumando B en cada iteración.
    
    :param limite: Número límite superior
    :param A: Valor inicial
    :param B: Incremento en cada paso
    :return: Cantidad de veces que A se suma hasta alcanzar el límite
    """
    if A > limite:
        return 0  # Si A ya es mayor que el límite, no se hacen iteraciones
    if B <= 0:
        raise ValueError("El incremento B debe ser mayor que 0.")

    contadorSecuencia = 0
    minimodulo = 0
    contador = 0  # Inicializa el contador de iteraciones

    while contadorSecuencia <= limite:
        print(contadorSecuencia)  # Imprimir el estado actual
        
        if contador % 2 != 0:  # Si el contador es impar, suma A
            contadorSecuencia += A
            minimodulo += 1
        else:  # Si el contador es par, suma B
            contadorSecuencia += B

        contador += 1  # Incrementar el contador en cada iteración

    return minimodulo

# Ejemplo de uso
limite = 100
A = 5
B = 1

resultado = contar_iteraciones(limite, A, B)
print(f"La cantidad de veces que A cabe hasta el límite es: {resultado}")
'''



# for i in range(1, 13):  # De 1 a 12
#     # print(f"{i:02d}")  # Formato de dos dígitos
#     mes = "{:02d}".format(i)
#     fecha = "12-" + str(mes) + "-21"
#     print(fecha)


from openpyxl import Workbook

# Crear un nuevo libro de Excel y seleccionar la hoja activa
wb = Workbook()
ws = wb.active
ws.title = "Datos"

# Datos de ejemplo para guardar en columnas
nombres = ["Ana", "Juan", "Luis"]
edades = [25, 30, 22]
ciudades = ["CDMX", "Guadalajara", "Monterrey"]

# Encabezados en la primera fila
ws.cell(row=1, column=1, value="Nombre")
ws.cell(row=1, column=2, value="Edad")
ws.cell(row=1, column=3, value="Ciudad")

# Guardar los datos en columnas usando un bucle
for i in range(len(nombres)):  # Iterar sobre los datos
    ws.cell(row=i+2, column=1, value=nombres[i])  # Columna 1: Nombres
    ws.cell(row=i+2, column=2, value=edades[i])   # Columna 2: Edades
    ws.cell(row=i+2, column=3, value=ciudades[i]) # Columna 3: Ciudades

# Guardar el archivo
wb.save("datos_columnas.xlsx")

print("Datos guardados en 'datos_columnas.xlsx'")
