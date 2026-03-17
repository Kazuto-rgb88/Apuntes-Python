class Perro:
    def __init__(self, nombre):
        # Al asignar aquí, Python AUTOMÁTICAMENTE llama al @nombre.setter
        self.nombre = nombre 
    
    # Este es el GETTER: para leer el nombre
    @property
    def nombre(self):
        print("-> Leyendo nombre (Getter)")
        return self.__nombre

    # Este es el SETTER: para cambiar el nombre con reglas
    @nombre.setter
    def nombre(self, nombre):
        print("-> Validando y guardando nombre (Setter)")
        # .strip() quita espacios. Si el nombre no está vacío, lo guarda.
        if nombre.strip():
            self.__nombre = nombre
        else:
            print("Error: El nombre no puede estar vacío.")

# --- PRUEBA ESTO ---
perro = Perro("Chocolo") # Esto imprime "pasando por setter"
print(perro.nombre)      # Esto imprime "pasando por getter" y luego "Chocolo"

perro.nombre = "   "     # Intenta poner un nombre vacío
print(perro.nombre)      # Verás que sigue siendo "Chocolo" porque el setter lo protegió