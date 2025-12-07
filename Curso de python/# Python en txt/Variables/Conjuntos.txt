# =============================================
# FUNDAMENTOS DE CONJUNTOS EN PYTHON
# =============================================

# Creando conjuntos de diferentes formas
print("=== CREACIÓN DE CONJUNTOS ===")

# Método 1: usando set() con una lista
conjunto = set(["Dato1"])
print(f"Conjunto creado con set(): {conjunto}")

# Método 2: usando llaves directamente (más común)
conjunto_simple = {"Dato1", "Dato2", "Dato3"}
print(f"Conjunto creado con llaves: {conjunto_simple}")

# =============================================
# CONJUNTOS INMUTABLES (frozenset)
# =============================================

print("\n=== CONJUNTOS INMUTABLES (frozenset) ===")

# frozenset crea un conjunto inmutable que puede ser elemento de otro conjunto
conjunto_inmutable = frozenset({"Dato1", "Dato2"})
print(f"Conjunto inmutable (frozenset): {conjunto_inmutable}")

# Podemos usar frozenset como elemento de otro conjunto normal
conjunto_anidado = {conjunto_inmutable, "Dato3"}
print(f"Conjunto con frozenset anidado: {conjunto_anidado}")

# Esto NO funcionaría con un conjunto normal:
# conjunto_normal = {"Dato1", "Dato2"}
# conjunto_error = {conjunto_normal, "Dato3"}  # TypeError: unhashable type: 'set'

# =============================================
# TEORÍA DE CONJUNTOS - OPERACIONES
# =============================================

print("\n=== TEORÍA DE CONJUNTOS ===")

# Definimos dos conjuntos para las operaciones
A = {1, 3, 5, 7, 9}
B = {1, 3, 7}
C = {2, 4, 6}

print(f"Conjunto A: {A}")
print(f"Conjunto B: {B}")
print(f"Conjunto C: {C}")

# SUBCONJUNTO
print("\n--- SUBCONJUNTOS ---")
# Verificamos si B es subconjunto de A (todos los elementos de B están en A)
resultado_subset = B.issubset(A)
resultado_operador = B <= A
print(f"¿B es subconjunto de A? issubset(): {resultado_subset}")
print(f"¿B es subconjunto de A? (<=): {resultado_operador}")

# Subconjunto propio (B ⊆ A pero B ≠ A)
resultado_subpropio = B < A
print(f"¿B es subconjunto propio de A? (<): {resultado_subpropio}")

# SUPERCONJUNTO
print("\n--- SUPERCONJUNTOS ---")
# Verificamos si A es superconjunto de B (A contiene todos los elementos de B)
resultado_superset = A.issuperset(B)
resultado_operador_super = A >= B
print(f"¿A es superconjunto de B? issuperset(): {resultado_superset}")
print(f"¿A es superconjunto de B? (>=): {resultado_operador_super}")

# Superconjunto propio (A ⊇ B pero A ≠ B)
resultado_supperpropio = A > B
print(f"¿A es superconjunto propio de B? (>): {resultado_supperpropio}")

# CONJUNTOS DISJUNTOS
print("\n--- CONJUNTOS DISJUNTOS ---")
# Verificamos si dos conjuntos no tienen elementos en común
resultado_disjoint_AB = A.isdisjoint(B)
resultado_disjoint_AC = A.isdisjoint(C)
print(f"¿A y B son disjuntos? {resultado_disjoint_AB} (tienen elementos en común)")
print(f"¿A y C son disjuntos? {resultado_disjoint_AC} (no tienen elementos en común)")

# =============================================
# OPERACIONES ADICIONALES ÚTILES
# =============================================

print("\n=== OPERACIONES ADICIONALES ===")

# Unión
union = A | B  # Equivale a A.union(B)
print(f"Unión A ∪ B: {union}")

# Intersección
interseccion = A & B  # Equivale a A.intersection(B)
print(f"Intersección A ∩ B: {interseccion}")

# Diferencia
diferencia = A - B  # Equivale a A.difference(B)
print(f"Diferencia A - B: {diferencia}")

# Diferencia simétrica
dif_simetrica = A ^ B  # Equivale a A.symmetric_difference(B)
print(f"Diferencia simétrica A Δ B: {dif_simetrica}")

# =============================================
# VERIFICACIÓN DE ELEMENTOS
# =============================================

print("\n=== VERIFICACIÓN DE ELEMENTOS ===")
print(f"¿Está el 3 en A? {3 in A}")
print(f"¿Está el 10 en A? {10 in A}")
