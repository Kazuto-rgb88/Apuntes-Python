import random
import string

lista = [1, 2, 3, 4, 5, 6, 7, 8]
lista2 = [1, 2, 3, 4, 5, 6, 7, 8]
random.shuffle(lista)
print(
    random.random(),
    random.randint(1, 10),
    lista, # la opción de random.shuffle, por lo que imprimirá su función.
    random.choice(lista2),
    random.choices(lista2, k=3),
    "".join(random.choices("abcdefghi., 123", k=3)),
)
# así se hacen contraseñas aleatorias
chars = string.ascii_letters
digitos = string.digits
selection = random.choices(chars + digitos, k=16)
# print(selection)

contrasenya = "".join(selection)
print(contrasenya)