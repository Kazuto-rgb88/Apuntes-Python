try:
    n1 = int(input("Ingresa el primer número: "))
except Exception as e: # Value error también existe
    print("Ocurrió un error")
finally:
    print("se ejecuta siempre")