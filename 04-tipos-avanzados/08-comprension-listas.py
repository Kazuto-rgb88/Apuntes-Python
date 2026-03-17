usuarios = [
    ["Chanchito", 4],
    ["Felipe", 2],
    ["Angela", 5]
]

# nombres = []
# for usuario in usuarios:
#   nombres.append(usuario[0])
# print(nombres)

# nombres = [usuario[0] for usuario in usuarios]

nombres = [usuario for usuario in usuarios if usuario[1] > 2] # esto es filtrar datos
print(nombres) # fue lo mismo que el código comentado, pero fue mucho mejor.


# menosUsuarios = list(filter(lambda usuario: usuarios[1]))
# nombres = list(map(lambda usuario: usuario[0], usuarios))