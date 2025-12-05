from pyDatalog import pyDatalog

pyDatalog.create_terms('ID, N, P, V, S, articulo, inventario_total, en_existencia')

+articulo(101, 'Sofá Cama', 5500, 15, 4)
+articulo(102, 'Mesa de Centro', 1200, 45, 0)
+articulo(103, 'Lámpara Pie', 800, 60, 12)
+articulo(104, 'Silla Ergonómica', 2500, 30, 8)
+articulo(105, 'Estante Libros', 1800, 20, 0)
+articulo(106, 'Escritorio L', 3200, 10, 5)

inventario_total(ID, N, P, V, S) <= articulo(ID, N, P, V, S)

en_existencia(ID, N, P, V, S) <= articulo(ID, N, P, V, S) & (S > 0)

print("=== CATÁLOGO COMPLETO (Base de Datos) ===")
print(inventario_total(ID, N, P, V, S))

print("\n=== ARTÍCULOS DISPONIBLES (Stock > 0) ===")
print(en_existencia(ID, N, P, V, S))

print("\n=== TOP VENTAS (Ordenado por mayor número de ventas) ===")
datos = inventario_total(ID, N, P, V, S)
ranking_ventas = sorted(datos.data, key=lambda x: x[3], reverse=True)

print(f"{'ID':<5} | {'PRODUCTO':<18} | {'VENTAS':<8} | {'STOCK':<5}")
print("-" * 45)
for item in ranking_ventas:
    print(f"{item[0]:<5} | {item[1]:<18} | {item[3]:<8} | {item[4]:<5}")