class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    # ESTO ES MAGIA: Define qué pasa cuando haces print(perro)
    def __str__(self):
        return f"Clase Perro: Nombre {self.nombre}, Edad {self.edad}"

    # OTRA MAGIA: Define qué pasa si borras el objeto
    def __del__(self):
        print(f"Adiós, {self.nombre}... el objeto ha sido eliminado de la memoria.")

    def habla(self):
        print(f"{self.nombre} dice: Guau!")

# --- PRUEBA ---
perro = Perro("Chocolo", 3)

# Ahora esto ya no imprime un código raro, imprime tu frase:
print(perro) 

# Esto ahora guarda la frase en la variable 'texto'
texto = str(perro) 
print(f"Variable texto dice: {texto}")