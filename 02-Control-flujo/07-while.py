numero = 10
while numero < 100:
    print(numero)
    numero *= 2

comando = ""

while comando.lower() != "salir":
    comando = input("$ ")
    print(comando)