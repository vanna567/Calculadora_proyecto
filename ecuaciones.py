import math
import cmath

#Crear la función ¨calcular_discriminantes¨ que reciba los coeficientes
#a, b, c de una ecuación cuadrática ax^2 + bx + c = 0 y devuelva las raíces de la ecuación
def calcular_discriminantes(a, b, c):
    return b**2 - 4*a*c

#Crear la funcion ¨calcular_raices¨
def calcular_raices(a, b, c):
    delta = calcular_discriminantes(a, b, c)
    #Toleracnia para evitar errores de precisión decimal
    #1e-12 sirve para 
    tolerancia = 1e-12 * max(b**2, abs(4 * a * c), 1)

    if abs(delta) <= tolerancia:
        delta = 0

    if delta >= 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        tipo = "Reales"

    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        tipo = "Complejas"
    return {
        "delta": delta,
        "tipo": tipo,
        "x1": x1,
        "x2": x2
    }

#Crear la funcion ¨calcular_vertices¨
def calcular_vertice(a, b, c):
    xv = -b/(2 * a)
    yv = a * xv**2 + b * xv + c
    return {xv, yv}
