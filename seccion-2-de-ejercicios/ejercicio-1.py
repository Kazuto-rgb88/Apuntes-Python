total_cuenta = float(input("Ingrese el total de la cuenta: "))

if total_cuenta == 0:
    print("El total de la cuenta no puede ser 0.")
    exit()
if total_cuenta < 0:
    print("El total de la cuenta no puede ser negativo.")
    exit()

pago_cliente = float(input("Ingrese el pago del cliente"))

if pago_cliente == 0:
    print("El cliente ha pagado el monto exacto, no es necesario dar cambio")
elif pago_cliente < total_cuenta:
    print(f"El cliente pagó menos del monto, faltan {falta} dolares para completar el pago")
else:
    cambio = pago_cliente - total_cuenta:
    print(f"El cliente ha pagado de más, el cambio son {cambio} de dolares")