numeros = (1, 2, 3) + (4, 5, 6)
print(numeros) #las tuplas son igualitas a las listas, solo que no se puede modificar ni agregar nada a lo ya existente

punto = tuple([1, 2]) # lo transforma en una tupla
print(punto)
menosNumeros = numeros[2]
print(menosNumeros)
primero, segundo, *otros = numeros
print(primero, segundo, otros)