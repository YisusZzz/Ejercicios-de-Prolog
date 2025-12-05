from pyDatalog import pyDatalog

pyDatalog.create_terms('N, F, numero, tiene_factor, es_primo')

lista_numeros = list(range(10, 41))

for i in lista_numeros:
    +numero(i)
    for j in range(2, i):
        if i % j == 0:
            +tiene_factor(i, j)

es_primo(N) <= numero(N) & (N > 1) & ~tiene_factor(N, F)

print("\n>>> LISTADO DE NÚMEROS PRIMOS ENCONTRADOS <<<")
print(es_primo(N))

print("\n>>> NÚMEROS COMPUESTOS (NO PRIMOS) DETECTADOS <<<")
for n in lista_numeros:
    if not es_primo(n):
        print(f"El número {n} no es primo (tiene divisores).")