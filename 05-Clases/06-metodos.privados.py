class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular          # Propiedad PÚBLICA
        self.__saldo = saldo_inicial    # Propiedad PRIVADA (con __)

    # Método PÚBLICO para ver el saldo (porque el saldo es privado)
    def consultar_saldo(self):
        return f"El saldo de {self.titular} es: {self.__saldo}"

    # Método PRIVADO: algo que solo la clase hace internamente
    def __verificar_fondos(self, monto):
        return self.__saldo >= monto

    def retirar(self, monto):
        # Usamos el método privado para validar antes de entregar dinero
        if self.__verificar_fondos(monto):
            self.__saldo -= monto
            print(f"Retiro exitoso de {monto}")
        else:
            print("Fondos insuficientes.")

# --- PRUEBA EN CONSOLA ---
mi_cuenta = CuentaBancaria("Joseph", 1000)

print(mi_cuenta.titular)      # Funciona: Es público.
print(mi_cuenta.consultar_saldo()) # Funciona: Usamos un puente público.

# print(mi_cuenta.__saldo)    # ERROR: Python dirá que no existe.
# mi_cuenta.__verificar_fondos(500) # ERROR: No puedes llamar métodos privados fuera.