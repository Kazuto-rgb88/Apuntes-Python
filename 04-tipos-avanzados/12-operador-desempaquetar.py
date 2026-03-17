lista1 = [1, 2, 3, 4]
print(1, 2, 3, 4)
print(*lista1)

lista2 = [5, 6]

combinada = [*lista1, *lista2]
print(combinada)

# también sirve para los diccionarios

punto1 = { "x": 19}
punto2 = { "y": 15}
nuevoPunto = {**punto1, **punto2}
print(nuevoPunto)