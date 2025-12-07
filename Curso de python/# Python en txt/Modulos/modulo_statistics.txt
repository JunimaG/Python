import statistics as stats

print("\n=== MÓDULO STATISTICS ===")

datos = [23, 45, 67, 23, 89, 45, 67, 23, 12, 78]

print(f"Datos: {datos}")
print(f"Media: {stats.mean(datos):.2f}")
print(f"Mediana: {stats.median(datos)}")
print(f"Moda: {stats.mode(datos)}")
print(f"Desviación estándar: {stats.stdev(datos):.2f}")
print(f"Varianza: {stats.variance(datos):.2f}")
