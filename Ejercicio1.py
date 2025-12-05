from pyDatalog import pyDatalog

pyDatalog.create_terms('padre, madre, abuelo, abuela, hermano, tio, X, Y, Z')

# --- Hechos (Base de Conocimiento) ---
# Ricardo y Elena son los abuelos
+padre('Ricardo', 'Patricia')
+padre('Ricardo', 'Fernando')
+madre('Elena', 'Patricia')
+madre('Elena', 'Fernando')

+madre('Patricia', 'Mario')
+madre('Patricia', 'Sofía')
+padre('Hugo', 'Mario')
+padre('Hugo', 'Sofía')

# --- Reglas (Lógica) ---
# Reglas de Abuelo
abuelo(X, Y) <= padre(X, Z) & padre(Z, Y)
abuelo(X, Y) <= padre(X, Z) & madre(Z, Y)

abuela(X, Y) <= madre(X, Z) & padre(Z, Y)
abuela(X, Y) <= madre(X, Z) & madre(Z, Y)

# Reglas de Hermano (distinto de sí mismo)
hermano(X, Y) <= padre(Z, X) & padre(Z, Y) & (X != Y)
hermano(X, Y) <= madre(Z, X) & madre(Z, Y) & (X != Y)

tio(X, Y) <= hermano(X, Z) & padre(Z, Y)
tio(X, Y) <= hermano(X, Z) & madre(Z, Y)

# --- Consultas ---
print("ABUELOS de Mario")
print(abuelo(X, 'Mario'))

print("\nABUELAS de Mario")
print(abuela(X, 'Mario'))

print("\nHERMANOS de Mario")
print(hermano(X, 'Mario'))

print("\nTÍOS de Mario")
print(tio(X, 'Mario'))