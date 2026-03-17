mascotas = ["Pelusa", "pulga", "Copito", "Wolfgang", "Gringo"]

mascotas.insert(1, "Melvin")
mascotas.append("Chanchito triste") # lo agrega al final

mascotas.remove("Pulga") # remueve el primero así que toca contar más veces para agregar esto
mascotas.pop(1)
del mascotas[0]
mascotas.clear()
print(mascotas)