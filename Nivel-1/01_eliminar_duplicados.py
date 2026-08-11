def eliminar_duplicados(arreglo):
    return list(set(arreglo))

# --- PRUEBAS Y CASOS LÍMITE ---
inventario = ["correa", "croquetas", "correa", "juguete", "hueso", "croquetas"]
print("Caso 1 (Normal):", eliminar_duplicados(inventario))

numeros = [1, 1, 2, 3, 3, 3, 4, 5, 5]
print("Caso 2 (Números):", eliminar_duplicados(numeros))

vacio = []
print("Caso 3 (Vacío):", eliminar_duplicados(vacio))

identicos = ["a", "a", "a", "a"]
print("Caso 4 (Idénticos):", eliminar_duplicados(identicos))