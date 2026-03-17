class MiError():
    "Esta clase es para representar mi error"

    def __init__(self, mensaje, codigo):
        self.mensaje = mensaje
        self.codigo = codigo

    def __str__(self):
        return f"{self.mensaje} - código: {self.codigo}"

def division(n = 0):
    if n == 0
    raise MiError("no se puede diviridr por 0")
    return 5/2

try:
    division()
except MiError as e:
    print(e)