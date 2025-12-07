# DEFINICIÓN DEL DICCIONARIO
diccionario = {
    "nombre": "Juan",
    "apellido": "Gatica", 
    "número": 1000000
}

print("Diccionario original:", diccionario)

# 1. OBTENER CLAVES CON .keys()
# Retorna un objeto dict_keys (iterable) con todas las claves
claves = diccionario.keys()
print("\n1. Claves del diccionario:", claves)

# 2. OBTENER VALOR CON .get() - FORMA SEGURA
# Ventaja: si la clave no existe, retorna None en lugar de generar error
valor_inexistente = diccionario.get("gdgedkg")
print("2. Valor de clave inexistente:", valor_inexistente)

# Podemos especificar un valor por defecto
valor_con_default = diccionario.get("gdgedkg", "Clave no encontrada")
print("   Valor con default:", valor_con_default)

# 3. ELIMINAR ELEMENTO CON .pop()
# Elimina la clave "número" y retorna su valor
valor_eliminado = diccionario.pop("número")
print(f"\n3. Se eliminó la clave 'número' con valor: {valor_eliminado}")
print("   Diccionario después de pop:", diccionario)

# 4. OBTENER ELEMENTOS ITERABLES CON .items()
# Retorna un objeto dict_items con pares (clave, valor)
elementos_iterables = diccionario.items()
print("\n4. Elementos iterables (clave, valor):", elementos_iterables)

# Podemos iterar sobre los elementos
print("   Recorriendo elementos:")
for clave, valor in elementos_iterables:
    print(f"   - {clave}: {valor}")

# OPERACIONES ADICIONALES ÚTILES

# 5. OBTENER TODOS LOS VALORES CON .values()
valores = diccionario.values()
print("\n5. Valores del diccionario:", valores)

# 6. VERIFICAR EXISTENCIA DE CLAVE
existe_nombre = "nombre" in diccionario
existe_telefono = "teléfono" in diccionario
print(f"\n6. Verificación de claves:")
print(f"   ¿Existe 'nombre'? {existe_nombre}")
print(f"   ¿Existe 'teléfono'? {existe_telefono}")

# 7. ACTUALIZAR DICCIONARIO
diccionario.update({"edad": 30, "ciudad": "Madrid"})
print("\n7. Diccionario actualizado:", diccionario)

# Estado final del diccionario
print(f"\n--- ESTADO FINAL DEL DICCIONARIO ---")
print(diccionario)
