def aplicar_promocion(compras):
    clientes_con_promocion= []

    for cliente, monto in compras.items():
        if monto >= 150:
            clientes_con_promocion.append(cliente)

    return clientes_con_promocion
# otra solución

#def aplicar_promocion(compras):
   # clientes_con_promocion = [cliente for cliente, monto in compras.items() if monto >= 150]

  #  return clientes_con_promocion