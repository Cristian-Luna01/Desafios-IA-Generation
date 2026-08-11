# 1. Encontrar el valor máximo sin usar max()
def encontrar_maximo(arreglo):
    # Caso límite: Si el array está vacío, evitamos que el programa truene
    if not arreglo:
        return None
    
    # Asumimos que el primer elemento es el máximo
    maximo_actual = arreglo[0]
    
    # Iteramos por cada número del array
    for numero in arreglo:
        if numero > maximo_actual:
            maximo_actual = numero # Actualizamos si encontramos uno mayor
            
    return maximo_actual

# 2. Determinar la longitud de una cadena sin usar len()
def longitud_cadena(cadena):
    contador = 0
    # Iteramos carácter por carácter sumando 1 al contador
    for caracter in cadena:
        contador += 1
    return contador

# --- PRUEBAS ---
arreglo_prueba = [15, 42, 4, 99, 23, 8]
texto_prueba = "Desarrollo FullStack"

print(f"El valor máximo del array es: {encontrar_maximo(arreglo_prueba)}") # 99
print(f"La longitud de la cadena es: {longitud_cadena(texto_prueba)}") # 20