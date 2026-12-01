from ecuaciones import calcular_raices

def resolver_desigualdad(a, b, c, operador):
    #Resolver la desigualdad cuadrática
    if operador not in["<", ">", "<=", ">="]:
        raise ValueError("Operador no valido")

    #Si a es igual a 0
    if a == 0:
        raise ValueError("Valor no valido")
    resultado = calcular_raices (a, b, c)
    delta = resultado["delta"]
    
    #Si no existen raices reales
    if delta < 0: #si el discriminante es menor que cero
        signo = "positivo" if a > 0 else "negativo"
        #verificar que existe la desigualdad y los signos
        cumple = ((operador in (">", ">=") and a >0) 
                  or (operador in ("<", "<=") and a < 0))
        return {
            "raices": [], #aqui se guardan las raices que no son reales
            "signos": [signo],
            "intervalos": ["Todos los números reales"] if not cumple else [],
            "pasos": f"Discriminante negativo ({delta}), la parábola no corta el eje x. La parábola es {signo}. La desigualdad se cumple para todos los números reales." if cumple else f"Discriminante negativo ({delta}), la parábola no corta el eje x. La parábola es {signo}. La desigualdad no se cumple para ningún número real."
        }

    x1 = resultado["x1"].real
    x2 = resultado["x2"].real

    #Ordenar las raíces sorted(x1, x2)
    r1, r2 = sorted([x1, x2])
    incluye_cero = operador in ("<=", ">=")
    busca_positivo = operador in (">", ">=")

    #Si es raiz doble, la solución es el intervalo abierto o cerrado dependiendo el signo
    #si no tiene cero no cumple la condición
    if delta == 0:
        signo = "positivo" if a > 0 else "negativo"
        cumple_lados = ({busca_positivo and a > 0} or (not busca_positivo and a < 0))
        if cumple_lados:
            if incluye_cero:
                intervalos = ["Todos los reales"]
            else:
                 #este es de menos infinito hasta mas infinito
                intervalos = [f"-∞, {r1:.2f}", f"{r1:.2f}, ∞"]
        else:
            #la saca de la lista si no cumple las condiciones anteriores, si no es raiz doble
            intervalos = [f"{{{r1:.2f}}}"] if incluye_cero else []
            return {
               "raices": [r1],
              "signos": [signo, signo],
              "intervalos": intervalos,
              "pasos": f"Discriminante cero ({delta}), la parábola toca el eje x en un punto ({r1:.2f}). La parábola es {signo}. La desigualdad se cumple en el intervalo {intervalos}."
           }
        
    #Si hay dos raices diferentes 
    signo_exterior = "positivo" if a > 0 else "negativo"
    signo_interior = "negativo" if a > 0 else "positivo"

    cumple_exterior = ((busca_positivo and a > 0) or (not busca_positivo and a < 0))
    cumple_interior = not cumple_exterior

    if cumple_exterior:
        if incluye_cero:
            intervalos = [f"(-∞, {r1:.2f}]", f"[{r2:.2f}, ∞)"]
        else:
            intervalos = [f"(-∞, {r1:.2f})", f"({r2:.2f}, ∞)"]
    elif cumple_interior:
        if incluye_cero:
            intervalos = [f"[{r1:.2f}, {r2:.2f}]"]
        else:
            intervalos = [f"({r1:.2f}, {r2:.2f})"]
    return {
        "raices" : [r1, r2],
        "intervalos" : intervalos,
        "signos" : [signo_exterior, signo_interior, signo_exterior],
        "pasos" : f"Discriminante positivo ({delta}), la parábola corta el eje x en dos puntos ({r1:.2f}, {r2:.2f}). La parábola es {signo_exterior} en los intervalos exteriores y {signo_interior} en el intervalo interior. La desigualdad se cumple en los intervalos {intervalos}."
    }

    
