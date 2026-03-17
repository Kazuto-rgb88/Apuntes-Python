try:
    n1 = int(input("Ingresa el primer número: "))
except Exception as e: # Value error también exoste
    print(type(e))
except NameError as e:
    print("Ocurrió un eorrro momsj")
