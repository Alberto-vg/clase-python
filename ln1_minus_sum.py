# ln1_minus_sum.py
# Aproximación de ln(1 - x) con suma de términos.
# Fórmula: ln(1 - x) = - sum_{n=1}^∞ (x^n / n), válida para |x| < 1.

import math

# 1) Entradas
x = float(input("Valor de x (|x| < 1): "))
n = int(input("Número de términos (n): "))

# 2) Cálculo de la sumatoria
suma = 0.0
for k in range(1, n + 1):
    suma += (x**k) / k

resultado = -suma

# 3) Comparación con valor real
real = math.log(1 - x)
error = abs(real - resultado)

print(f"\nAproximación: ln(1 - {x}) ≈ {resultado}")
print(f"math.log(1 - {x}) = {real}")
print(f"Error absoluto = {error}")

