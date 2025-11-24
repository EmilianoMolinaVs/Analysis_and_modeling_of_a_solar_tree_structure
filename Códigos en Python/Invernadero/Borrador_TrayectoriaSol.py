import numpy as np
import matplotlib.pyplot as plt
import math
from math import radians, degrees, sin, cos, asin, atan2, tan
from datetime import datetime

# Parámetros de la ubicación y fecha
latitude = 19.4326  # Latitud de la Ciudad de México
# declination = -23.44  # Declinación solar en grados (ejemplo: solsticio de invierno)
longitude = -99.1332  # Longitud de CDMX
altitude_observer = 0  # Altitud del observador en metros
fecha = "2024-12-28"
# Radio de la esfera celeste virtual
R = 6350  # Radio en km para simular la distancia en el horizonte visible

def fecha_to_dia(fecha):
    """
    Convierte una fecha en formato 'YYYY-MM-DD' al día del año.
    """
    fecha = datetime.strptime(fecha, '%Y-%m-%d')  # Convierte la cadena a fecha
    dia_del_anio = fecha.timetuple().tm_yday     # Obtiene el día del año
    print(f"El día del año para {fecha} es: {dia_del_anio}")
    return dia_del_anio

dia = fecha_to_dia(fecha)

def declinacion_solar(dia):
    # Constantes
    inclinacion = 23.45  # Inclinación axial en grados
    dias_anio = 365      # Días en un año
    dia_referencia = 81  # Día aproximado del equinoccio de primavera (21 de marzo)

    # Fórmula de declinación solar
    declination = inclinacion * math.sin(math.radians((360 / dias_anio) * (dia - dia_referencia)))
    return declination

declination = declinacion_solar(dia)
print(f"Declinación solar el día {dia}: {declination:.2f}°")


# Función para calcular altitud solar
def calculate_altitude(lat, delta, H):
    lat = radians(lat)
    delta = radians(delta)
    H = radians(H)
    return degrees(asin(sin(lat) * sin(delta) + cos(lat) * cos(delta) * cos(H)))

# Función para calcular acimut solar
def calculate_azimuth(lat, delta, H):
    lat = radians(lat)
    delta = radians(delta)
    H = radians(H)
    numerator = sin(H)
    denominator = cos(H) * sin(lat) - tan(delta) * cos(lat)
    azimuth = atan2(numerator, denominator)
    azimuth_deg = (degrees(azimuth) + 360) % 360  # Ajuste al rango [0, 360]
    return azimuth_deg

# Generar datos para el día completo
hours = np.linspace(6, 18, 100)  # De 0 a 24 horas
altitudes = []
azimuths = []

for hour in hours:
    H = 15 * (hour - 12)  # Ángulo horario en grados
    altitude = calculate_altitude(latitude, declination, H)
    azimuth = calculate_azimuth(latitude, declination, H)
    altitudes.append(altitude)
    azimuths.append(azimuth)

# Convertir a coordenadas cartesianas para la gráfica 3D
x = []
y = []
z = []

for i in range(len(altitudes)):
    alt = radians(altitudes[i])
    az = radians(azimuths[i])
    x.append(R * cos(alt) * sin(az))  # Proyección en X
    y.append(R * cos(alt) * cos(az))  # Proyección en Y
    z.append(R * sin(alt))  # Altitud

# Crear gráfica 3D
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# Graficar la trayectoria solar
ax.plot(x, y, z, label="Trayectoria Solar", color="orange")

# Añadir el punto sobre el que se mide el ángulo (observador)
ax.scatter(0, 0, 0, color='red', s=100, label='Observador')

# Configuración de etiquetas
ax.set_xlabel("X (Km)")
ax.set_ylabel("Y (Km)")
ax.set_zlabel("Altitud (Km)")
ax.set_title("Trayectoria Solar - CDMX (Km)")
ax.legend()

plt.show()
