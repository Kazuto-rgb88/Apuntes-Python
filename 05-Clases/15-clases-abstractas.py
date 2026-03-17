from abc import ABC, abstractclassmethod
    
    def __init__(self):
        if not self.tabla:
            print("Error, tienes que definir una tabla")

    def guardar(self):
    print(f"guardando {self.tabla} en BBDD")

    @classmethod
    def buscar_por_id(self, _id):
    print(f"buscando por id {id}, en la tabla {set.tabla}")

class Usuario(Model):
    tabla = "Usuario"

usuario = Usuario

usuario.guardar()
Usuario.buscar_por_id(123)