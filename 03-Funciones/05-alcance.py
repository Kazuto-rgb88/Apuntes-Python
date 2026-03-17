saludo = "Hola global"


def saludar():
    global saludo # esto es una mala práctica, usar variables o funciones globales
    saludo = "Hola Mundo"


def saludaChanchito():
    saludo = "Hola Chanchito"
    print(saludo)

print(saludo)
saludar()
print(saludo)