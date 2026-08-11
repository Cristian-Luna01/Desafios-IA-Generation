def es_palindromo(variable):
    # 1. Convertimos a string por si entra un número
    # 2. Pasamos a minúsculas (.lower())
    # 3. Quitamos los espacios (.replace())
    cadena_limpia = str(variable).lower().replace(" ", "")
    
    # Comparamos la cadena limpia con su versión invertida usando slicing
    return cadena_limpia == cadena_limpia[::-1]

# --- PRUEBAS Y CASOS LÍMITE ---
print("Prueba 'Ana':", es_palindromo("Ana")) # True
print("Prueba 'Anita lava la tina':", es_palindromo("Anita lava la tina")) # True
print("Prueba 'Hola':", es_palindromo("Hola")) # False
print("Prueba 12321 (Número):", es_palindromo(12321)) # True
print("Prueba caso límite (Un solo carácter 'a'):", es_palindromo("a")) # True