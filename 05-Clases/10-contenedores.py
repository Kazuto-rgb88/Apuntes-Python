class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
    
    def __str__(self):
        return f"Producto: {self.nombre} - Precio: {self.precio}"
    

class Categoria:
    producto = []

    def __init__(self, nombre, productos):
        self.nombre = nombre
        self.producto = productos 
    
    def agregar(self, producto)
        self.productos.append(producto)
    
    def imprimir(self):
        for producto in self.productos:
            print(producto)

kayak = Producto("Kayak", 1000)
bicicleta = Producto("Bicicleta", 750)
surfboard = Producto("Surfboeard", 500)
deportes = Categoria("Deportes", [kayak, bicicleta])
deportes.agregar(surfboard)
deportes.imprimir()
# Plus de contenido
class Perro:
    def __init__(self, nombre):
        self.nombre = nombre

class Manada:
    def __init__(self):
        # El contenedor TIENE una lista vacía por dentro
        self.perros = []

    def agregar_perro(self, perro):
        # Aquí metemos un objeto dentro de otro
        self.perros.append(perro)

    def mostrar_manada(self):
        for p in self.perros:
            print(f"En la manada está: {p.nombre}")

# --- ASÍ SE USA ---
chocolo = Perro("Chocolo")
kaiser = Perro("Kaiser")

mi_manada = Manada()      # Creamos el contenedor
mi_manada.agregar_perro(chocolo) # Metemos al objeto 1
mi_manada.agregar_perro(kaiser)  # Metemos al objeto 2

mi_manada.mostrar_manada()