import openpyxl

def fill_empty_cells(files, output_file):
    # Cargar el primer archivo como base
    base_wb = openpyxl.load_workbook(files[0])
    base_ws = base_wb.active
    
    # Recorrer los archivos restantes
    for file in files[1:]:
        wb = openpyxl.load_workbook(file)
        ws = wb.active
        
        # Rellenar las celdas vacías en la base con los datos del archivo actual
        for row in range(1, base_ws.max_row + 1):
            for col in range(1, base_ws.max_column + 1):
                if base_ws.cell(row=row, column=col).value is None:
                    base_ws.cell(row=row, column=col).value = ws.cell(row=row, column=col).value
                    
        print(f"Terminó el archivo: {file}")
    
    # Guardar el nuevo archivo con las celdas llenas
    base_wb.save(output_file)

# Lista de archivos Excel
files = ["DatosHojas\Hoja1.xlsx", "DatosHojas\Hoja2.xlsx", "DatosHojas\Hoja3.xlsx", 
         "DatosHojas\Hoja4.xlsx", "DatosHojas\Hoja5.xlsx", "DatosHojas\Hoja6.xlsx",
         "DatosHojas\Hoja7.xlsx", "DatosHojas\Hoja8.xlsx"]

# Nombre del archivo de salida
output_file = "archivo_combinado.xlsx"

# Llamar a la función para llenar las celdas vacías
fill_empty_cells(files, output_file)
