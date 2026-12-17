lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

resultado = []

for i in range(len(lista1)):
    suma = lista1[i] + lista2[i]
    resultado.append(suma)

print(resultado)  # [5, 7, 9]