def eliminar_duplicados(arreglo):
    # La conversión a 'set' elimina automáticamente los duplicados
    return list(set(arreglo))

# --- PRUEBAS Y CASOS LÍMITE ---
# Caso 1: Array normal (simulando un inventario de tienda de mascotas)
inventario = ["correa", "croquetas", "correa", "juguete", "hueso", "croquetas"]
print("Caso 1 (Normal):", eliminar_duplicados(inventario))

# Caso 2: Array con números y duplicados seguidos
numeros = [1, 1, 2, 3, 3, 3, 4, 5, 5]
print("Caso 2 (Números):", eliminar_duplicados(numeros))

# Caso 3: Caso límite - Array vacío
vacio = []
print("Caso 3 (Vacío):", eliminar_duplicados(vacio))

# Caso 4: Caso límite - Todos los elementos son idénticos
identicos = ["a", "a", "a", "a"]
print("Caso 4 (Idénticos):", eliminar_duplicados(identicos))