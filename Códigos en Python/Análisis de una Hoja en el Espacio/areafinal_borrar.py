import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline
from scipy.integrate import quad

# Puntos proporcionados
x = [0, 30, 60, 90, 120, 150, 180]
y = [0, 433.73, 996.96, 1265.24, 996.96, 433.73, 0]

# Crear más puntos de interpolación
x_new = np.linspace(min(x), max(x), 300)

# Realizar la interpolación cúbica
spl = make_interp_spline(x, y, k=3)
y_smooth = spl(x_new)

# Función interpolada para usar en la integral
def interpolated_function(x_val):
    return spl(x_val)

# Calcular la integral bajo la curva (área) entre los límites de 0 a 180
area_integral, _ = quad(interpolated_function, 0, 180)

# Encontrar el valor máximo y sus coordenadas
max_y = max(y_smooth)
max_x = x_new[np.argmax(y_smooth)]

# Gráfica tipo tallo y hoja
plt.stem(x, y, basefmt=" ", linefmt="C0-", markerfmt="C0o", use_line_collection=True)

# Agregar la curva interpolada
plt.plot(x_new, y_smooth, 'r--')

# Marcar el valor máximo en la gráfica con las coordenadas a un lado
plt.text(max_x + 10, max_y - 10, f'(90, {max_y:.2f})', fontsize=10, color='blue', ha='left', va='bottom')

# Agregar etiquetas y título
# plt.title(f'Energy conversion (Area: {area_integral:.2f})')
plt.title('Energy conversion')
plt.xlabel('Sun angle [deg]')
plt.ylabel('Power [W]')

# Mostrar la gráfica sin la leyenda
plt.grid(True)
plt.show()

# Mostrar el área calculada
print(f"El área bajo la curva es: {area_integral:.2f}")
