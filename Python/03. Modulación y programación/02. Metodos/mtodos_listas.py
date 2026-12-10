# Ejemplo completo de operaciones con listas en Python
# Este código demuestra las principales operaciones que se pueden realizar con listas

# =============================================
# CREACIÓN DE LISTAS
# =============================================

# Creando una lista usando list() - método formal
lista_formal = list([34, 56, 64, True])

# Forma más común y pythonic de crear listas
lista = [34, 56, 64, True]

print(f"Lista original: {lista}")

# =============================================
# OPERACIONES BÁSICAS CON LISTAS
# =============================================

# 1. Obtener la cantidad de elementos
cantidad_elementos = len(lista)
print(f"\n1. Cantidad de elementos: {cantidad_elementos}")

# 2. Agregar un elemento al final (append)
lista.append(98)
print(f"2. Después de append(98): {lista}")

# 3. Insertar un elemento en posición específica (insert)
lista.insert(2, "Elemento insertado")
print(f"3. Después de insert(2, 'Elemento insertado'): {lista}")

# 4. Extender la lista con múltiples elementos (extend)
lista.extend([2023, 2030, "Python"])
print(f"4. Después de extend([2023, 2030, 'Python']): {lista}")

# =============================================
# ELIMINACIÓN DE ELEMENTOS
# =============================================

# 5. Eliminar por índice (pop) - guardamos el elemento eliminado
elemento_eliminado = lista.pop(3)
print(f"\n5. Eliminado elemento en índice 3: {elemento_eliminado}")
print(f"   Lista después de pop(3): {lista}")

# 6. Eliminar por valor (remove)
# Verificamos primero si el elemento existe para evitar errores
elemento_a_remover = "Elemento insertado"
if elemento_a_remover in lista:
    lista.remove(elemento_a_remover)
    print(f"6. Después de remove('{elemento_a_remover}'): {lista}")
else:
    print(f"6. El elemento '{elemento_a_remover}' no está en la lista")

# =============================================
# ORDENAMIENTO Y BÚSQUEDA
# =============================================

# 7. Filtrar solo elementos numéricos para ordenar
lista_numerica = [elemento for elemento in lista if isinstance(elemento, (int, float))]
print(f"\n7. Elementos numéricos para ordenar: {lista_numerica}")

# 8. Ordenar lista numérica (sort)
if lista_numerica:
    lista_numerica.sort()
    print(f"8. Lista numérica ordenada: {lista_numerica}")
    
    # Orden descendente
    lista_numerica.sort(reverse=True)
    print(f"   Lista numérica orden descendente: {lista_numerica}")

# 9. Invertir el orden de la lista original (reverse)
lista_original_copia = lista.copy()
lista_original_copia.reverse()
print(f"9. Lista original invertida: {lista_original_copia}")

# 10. Buscar índice de un elemento (index)
elemento_buscar = 56
try:
    indice = lista.index(elemento_buscar)
    print(f"10. El elemento {elemento_buscar} se encuentra en el índice: {indice}")
except ValueError:
    print(f"10. El elemento {elemento_buscar} no se encuentra en la lista")

# =============================================
# OPERACIONES ADICIONALES ÚTILES
# =============================================

# 11. Contar ocurrencias de un elemento
conteo_56 = lista.count(56)
print(f"\n11. El número 56 aparece {conteo_56} veces en la lista")

# 12. Crear copia de la lista (importante para no modificar la original)
copia_lista = lista.copy()
print(f"12. Copia de la lista: {copia_lista}")

# 13. Unir listas con +
otra_lista = ["A", "B", "C"]
lista_combinada = lista + otra_lista
print(f"13. Listas combinadas: {lista_combinada}")

# 14. Verificar si un elemento existe
print(f"\n14. Verificaciones:")
print(f"    ¿64 está en la lista? {64 in lista}")
print(f"    ¿100 está en la lista? {100 in lista}")

# =============================================
# INFORMACIÓN FINAL
# =============================================

print(f"\n=== RESUMEN FINAL ===")
print(f"Lista final: {lista}")
print(f"Tipo de datos: {type(lista)}")
print(f"Cantidad final de elementos: {len(lista)}")
print(f"Elementos únicos: {set(lista)}")  # Convertir a set para ver elementos únicos

# Limpiar lista (descomentar si se desea usar)
# lista.clear()
# print(f"Lista después de clear(): {lista}")
