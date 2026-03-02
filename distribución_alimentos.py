import numpy as np
from scipy.optimize import linprog

# Costos de transporte (por unidad de alimento)
# [Bogota->A, Bogota->B, Bogota->C, Medellin->A, Medellin->B, Medellin->C]

costos = [4, 6, 9, 5, 4, 7]

# Restricciones de demanda de comunidades
A_eq = [
    [1, 0, 0, 1, 0, 0],  # Comunidad A
    [0, 1, 0, 0, 1, 0],  # Comunidad B
    [0, 0, 1, 0, 0, 1]   # Comunidad C
]

b_eq = [80, 60, 40]  # demanda de cada comunidad

# Restricciones de oferta de los centros
A_ub = [
    [1, 1, 1, 0, 0, 0],  # Bogotá
    [0, 0, 0, 1, 1, 1]   # Medellín
]

b_ub = [100, 100]  # capacidad máxima

# Resolver optimización
resultado = linprog(costos, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq)

print("Distribución óptima:")
print(resultado.x)

print("Costo mínimo total:")
print(resultado.fun)
