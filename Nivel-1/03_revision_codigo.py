# 1. Encontrar el valor máximo sin usar max()
def encontrar_maximo(arreglo):
    if not arreglo:
        return None
    
    maximo_actual = arreglo[0]
    
    for numero in arreglo:
        if numero > maximo_actual:
            maximo_actual = numero
            
    return maximo_actual

# 2. Determinar la longitud de una cadena sin usar len()
def longitud_cadena(cadena):
    contador = 0
    for caracter in cadena:
        contador += 1
    return contador

# --- PRUEBAS ---
arreglo_prueba = [15, 42, 4, 99, 23, 8]
texto_prueba = "Desarrollo FullStack"

print(f"El valor máximo del array es: {encontrar_maximo(arreglo_prueba)}") 
print(f"La longitud de la cadena es: {longitud_cadena(texto_prueba)}")