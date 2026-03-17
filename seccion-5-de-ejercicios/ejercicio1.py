class CajaRegistradora:
    def __init__(self):
        self.productos = []
    
    def agregar_producto(self, nombre, precio)
        self.productos.append({'nombre': nombre, 'precio': precio})

    def obtener_total(self):
        return sum(producto['precio'] for producto in self.productos)
    
    def listar_productos(self):
        return self.productos
    
    def dar_cambio(self, pago):
        total = self.obtener_total()
        if pago < total:
            return("El pago es insuficiente")
        self.productos = []
        return pago - total
    
    caja = CajaRegistradora()

    caja.agregar_producto('Manzana', 0.5)
    print("Totla:", caja.obtener_total())
    caja.agregar_producto('Pan', 1.0)

    print(caja.listar_productos())
    print("Total:", caja.obtener_total())
    print("Cambio:", caja.dar_cambio(2.0))
    print(caja.listar_productos())