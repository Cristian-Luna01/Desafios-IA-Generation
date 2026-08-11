def es_palindromo(variable):
    cadena_limpia = str(variable).lower().replace(" ", "")
    return cadena_limpia == cadena_limpia[::-1]

# --- PRUEBAS Y CASOS LÍMITE ---
print("Prueba 'Ana':", es_palindromo("Ana")) 
print("Prueba 'Anita lava la tina':", es_palindromo("Anita lava la tina")) 
print("Prueba 'Hola':", es_palindromo("Hola")) 
print("Prueba 12321 (Número):", es_palindromo(12321)) 
print("Prueba caso límite (Un solo carácter 'a'):", es_palindromo("a"))