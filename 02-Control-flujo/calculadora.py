print("Hola, bienvenidos a la calculadora")
print("Para salir escribe 'salir' aquí")
print("Las operaciones son suma, resta, multiplicación y división")

resultado = ""
while True:
    if not resultado:
        resultado = input("Ingrese un número: ")
        if resultado.lower == "salir":
            break
        resultado = int(resultado)
    op = input("Ingresa opearción: ")
    if op.lower() == "salir":
        break
    n2 = int("Ingresa el siguiente número")
    if n2.lower() == "salir":
        break
    n2 = int(n2)

    if op.lower == "suma":
        resultado += n2
    elif op.lower == "resta":
        resultado -= n2
    elif op.lower == "multiplicación":
        resultado *= n2
    elif op.lower == "división":
        resultado /= n2 
    else:
        print("Operación no válida")
        break

    print(f"El resultado fue {resultado}")