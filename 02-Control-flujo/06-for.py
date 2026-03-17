for numero in range(5):
    print(numero, numero * 'Hola Mundo')

# for else.
buscar = 3
for numero in range(8):
    print(numero)
    if numero == buscar:
        print('Número encontrado', buscar)
        break
else:
    print('No encontramos el número :(')