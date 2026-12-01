#Crear una función para que el usuario no pueda ingresar letras o espacios vacíos o un valor cero
def convertir_numero(valor, nombre):
    """Convierte una entrada a numero decimal"""
    #Sirve para que regrese un número entero o decimal
    try:
        return float(valor)
    except ValueError: raise ValueError(f"El coeficiente {nombre} debe ser un número")

def validar_coeficientes(a, b, c):
    if a == 0:
        raise ValueError("El coeficiente 'a' no puede ser cero")
    return True

def validar_operador (operador):
    operadores = ["<", ">", "<=", ">="]
    if operador not in operadores:
        raise ValueError("Seleccione un operador valido")
    return True