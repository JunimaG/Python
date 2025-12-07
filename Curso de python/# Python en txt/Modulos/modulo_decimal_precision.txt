from decimal import Decimal, getcontext

print("\n=== MÓDULO DECIMAL ===")

# Configurar precisión
getcontext().prec = 10

# Operaciones con precisión decimal
a = Decimal('0.1')
b = Decimal('0.2')
c = a + b

print(f"Decimal 0.1 + 0.2 = {c}")
print(f"Float 0.1 + 0.2 = {0.1 + 0.2}")
print(f"¿Son iguales? {c == Decimal('0.3')}")
