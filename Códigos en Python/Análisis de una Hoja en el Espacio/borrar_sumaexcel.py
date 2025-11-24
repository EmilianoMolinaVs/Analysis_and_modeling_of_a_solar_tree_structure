import openpyxl

# Carga el archivo de Excel
archivo = 'DatosHojas\Hoja1.xlsx'
wb = openpyxl.load_workbook(archivo)

# Selecciona la hoja activa o especifica una hoja
hoja = wb.active  # o wb['nombre_de_la_hoja']

# Especifica la columna que quieres sumar (por ejemplo, la columna 'B')
columna = 'H'

# Inicializa la suma
suma = 0

# Itera por las celdas de la columna desde la segunda fila (para evitar la cabecera)
for celda in hoja[columna][1:]:  # [1:] omite la primera fila
    if isinstance(celda.value, (int, float)):  # Asegúrate de que es un número
        suma += celda.value

print(f"La suma de la columna {columna} es: {suma}")
