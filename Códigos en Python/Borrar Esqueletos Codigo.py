import math
import numpy as np

def solve_quadratic(a, b, c):
    # Calcula el discriminante
    discriminant = b**2 - 4*a*c
    
    # Si el discriminante es positivo, hay dos soluciones reales
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        return x1, x2
    # Si el discriminante es igual a cero, hay una solución real (doble)
    elif discriminant == 0:
        x = -b / (2*a)
        return x
    # Si el discriminante es negativo, las soluciones son complejas
    else:
        real_part = -b / (2*a)
        imaginary_part = math.sqrt(abs(discriminant)) / (2*a)
        return complex(real_part, imaginary_part), complex(real_part, -imaginary_part)

# Ejemplo de uso
a = 25
b = -305
c = 244

soluciones = solve_quadratic(a, b, c)
print("Las soluciones son:", soluciones)





# Definimos dos vectores como arrays de NumPy
vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])

# Calculamos el producto punto utilizando numpy.dot()
producto_punto = np.dot(vector_a, vector_b)

print("El producto punto de los vectores es:", producto_punto)





from sympy import symbols, simplify

# Definir los símbolos y la expresión
x = symbols('x')
expr = (3*x + 12*x**2 + 12) - (10*x + 20*x**2 - 10)

# Simplificar la expresión
simplified_expr = simplify(expr)

print("La expresión simplificada es:")
print(simplified_expr)



from sympy import symbols, simplify, expand

# Definir los símbolos y la expresión
x = symbols('x')
expr = x + 3 - (x + 2)**2

# Expandir la expresión del lado derecho de la ecuación
expanded_expr = expand(expr)

# Simplificar la expresión
simplified_expr = simplify(expanded_expr)

print("La expresión simplificada es:")
print(simplified_expr)

