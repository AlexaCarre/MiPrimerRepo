# 1. leer n y m 
n, m = map(int, input().split())
# 2. leer los precios de los tv 
precios= list(map(int, input().split()))
# 3. seleccionar los negativos. (ordenar)
menores=0
# 4. sumar cada uno de los negatvos.
precios.sort()


for i in range(m):
    if precios[i]<0:
        menores+=-precios[i]
# 5. Imprimir
print(menores)