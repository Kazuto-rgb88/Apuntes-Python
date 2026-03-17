numeros = [2, 4, 1, 45, 72]

# numeros.sort(reverse=True)
numeros2 = sorted(numeros, reverse=True)
print(numeros)
print(numeros2)

usuarios = [["Chanchito", 4],
 ["Felipe", 2],
 ["Angela", 5]
 ]
def ordena(elemento):
    return elemento[1]
usuarios.sort(key=lambda el: el[1]) # para que sea al reves se agrega el reverse=True
print(usuarios)

# usuarios.sort(key=lambda el: el[1]) print(usuarios)