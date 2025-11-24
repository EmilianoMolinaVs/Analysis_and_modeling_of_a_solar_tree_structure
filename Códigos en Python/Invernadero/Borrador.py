# Código Prueba
# Este código emplea las funciones de cálculo de trayectoria del Sol de
# "Borrador_TrayectoriaSol" y entrega las posiciones ddel Sol relativas
# al observador para un momento en específico

import Funciones
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkcalendar import DateEntry


# Función para actualizar la gráfica
def actualizar_grafica():
    try:
        # Obtener valores ingresados
        x_val = float(entry_x.get())
        y_val = float(entry_y.get())
        z_val = float(entry_z.get())

        # Limpiar gráfica previa
        ax.clear()

        # Crear la gráfica
        ax.scatter(x_val, y_val, z_val, color='red', s=100, label="Punto ingresado")
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.legend()
        ax.set_title("Gráfica 3D")

        # Actualizar el canvas
        canvas.draw()
    except ValueError:
        resultado_label.config(text="Error: Ingrese solo números válidos")

# Crear ventana principal
root = tk.Tk()
root.title("Gráfica 3D Interactiva")
root.geometry("600x600")
root.configure(bg="#fdedec")

# Encabezado estético
header_frame = tk.Frame(root, bg="#fdedec", height=50)
header_frame.grid(row=0, column=0, columnspan=2, sticky="nsew")
header_label = tk.Label(header_frame, text="Invernadero ESFM", fg="#c0392b", bg="#fdedec", font=("Helvetica", 16, "bold"))
header_label.pack(pady=10)

# # Sección de entrada de datos
# frame_inputs = tk.Frame(root, bg="#E0F7FA")
# frame_inputs.pack(pady=20)

# Entradas para los datos
ttk.Label(root, text="X:").grid(row=1, column=0)
entry_x = ttk.Entry(root)
entry_x.grid(row=1, column=1)

ttk.Label(root, text="Y:").grid(row=2, column=0)
entry_y = ttk.Entry(root)
entry_y.grid(row=2, column=1)

ttk.Label(root, text="Z:").grid(row=3, column=0)
entry_z = ttk.Entry(root)
entry_z.grid(row=3, column=1)

# # Selector de fecha
# tk.Label(frame_inputs, text="Fecha:", bg="#E0F7FA").grid(row=3, column=0, padx=10)
# cal = DateEntry(frame_inputs, width=12, background='darkblue', foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy')
# cal.grid(row=3, column=1, padx=10)
# BORRADOR DE INTERFAZ GRÁFICA 
 
# Botón para graficar
boton = ttk.Button(root, text="Actualizar Gráfica", command=actualizar_grafica)
boton.grid(row=4, columnspan=2, pady=10)

# Etiqueta para mensajes
resultado_label = ttk.Label(root, text="")
resultado_label.grid(row=5, columnspan=2)

# Crear la figura y el lienzo
fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(111, projection='3d')
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().grid(row=6, columnspan=2)

# Iniciar la aplicación
root.mainloop()


# Datos del Modelo
latitud = 19.4326  # Latitud de la Ciudad de México
longitud = -99.1332  # Longitud de CDMX
fecha = "2024-12-28" # Fecha en formato YYYY-MM_DD
R = 6350  # Radio en km para simular la distancia en el horizonte visible
inicio = 6
fin = 18
hora = 6

datos = [inicio, fin, latitud, longitud, fecha, R, hora]



# Funciones.Graph_Trayectoria(datos) # Función que grafica la trayectoria del Sol
# Funciones.Posicion_Sol(datos)  




'''
def fecha_to_dia(fecha):
    fecha = datetime.strptime(fecha, '%Y-%m-%d')  # Convierte la cadena a fecha
    dia_del_anio = fecha.timetuple().tm_yday     # Obtiene el día del año
    print(f"El día del año para {fecha} es: {dia_del_anio}")
    return dia_del_anio


def declinacion_solar(dia):
    # Constantes
    inclinacion = 23.45  # Inclinación axial en grados
    dias_anio = 365      # Días en un año
    dia_referencia = 81  # Día aproximado del equinoccio de primavera (21 de marzo)

    # Fórmula de declinación solar
    declination = inclinacion * math.sin(math.radians((360 / dias_anio) * (dia - dia_referencia)))
    return declination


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


def Graph_Trayectoria(inicio, fin):
    
    # Calcula el día del año correpondiente a la fecha
    dia = fecha_to_dia(fecha)
    declination = declinacion_solar(dia)
    
    # Generar datos para el día completo
    hours = np.linspace(inicio, fin, 100)  # De 0 a 24 horas
    altitudes = []
    azimuths = []
    
    for hour in hours:
        H = 15 * (hour - 12)  # Ángulo horario en grados
        altitude = calculate_altitude(latitud, declination, H)
        azimuth = calculate_azimuth(latitud, declination, H)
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


def Posicion_Sol(hora):
    
    # Calcula el día del año correpondiente a la fecha
    dia = fecha_to_dia(fecha)
    declination = declinacion_solar(dia)
    
    # Generar datos para el día completo
    hours = np.linspace(6, 18, 100)  # De 0 a 24 horas
    altitudes = []
    azimuths = []
    
    for hour in hours:
        H = 15 * (hour - 12)  # Ángulo horario en grados
        altitude = calculate_altitude(latitud, declination, H)
        azimuth = calculate_azimuth(latitud, declination, H)
        altitudes.append(altitude)
        azimuths.append(azimuth)
        
    h = 15 * (hora - 12)  # Ángulo horario en grados
    Alt_deseada = radians(calculate_altitude(latitud, declination, h))
    Azi_deseada = radians(calculate_azimuth(latitud, declination, h))
    x_Sol = round((R * cos(Alt_deseada) * sin(Azi_deseada)), 3)  # Proyección en X
    y_Sol = round((R * cos(Alt_deseada) * cos(Azi_deseada)), 3)  # Proyección en Y
    z_Sol = round((R * sin(Alt_deseada)), 3)  # Altitud
    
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
    ax.scatter(0, 0, 0, color='blue', s=100, label='Observador')
    
    # Añadir la posición deseada por el usuario
    ax.scatter(x_Sol, y_Sol, z_Sol, color='red', s=100, label='Posición')
    print(f"La posición actual del Sol es: {x_Sol, y_Sol, z_Sol}")
    
    # Configuración de etiquetas
    ax.set_xlabel("X (Km)")
    ax.set_ylabel("Y (Km)")
    ax.set_zlabel("Altitud (Km)")
    ax.set_title("Trayectoria Solar - CDMX (Km)")
    ax.legend()
    
    plt.show()
    
    

'''
