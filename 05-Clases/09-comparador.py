class Coordenadas:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, otro):
        return self.lat == otro.lat and self.lon == otro.lon
    
    def __ne__(self, otro):
        return self.lat != otro.lat or self.lon != otro.lon
    
    def __lt__(self, otro):
        return self.lat + self.lon < otro.lat + otro.lon
    
    def __le__(self, otro):
        return self.lat + self.lon <= otro.lat + otro.lon

cords = Coordenadas(45, 27)
cords2 = Coordenadas(45, 27)
print(cords == cords2)
# plus de comparadores.
class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"{self.nombre} ({self.edad} años)"

    # MAGIA DE COMPARACIÓN: ¿Es este perro mayor que otro? (Greater Than)
    def __gt__(self, otro):
        return self.edad > otro.edad

    # MAGIA DE SUMA: ¿Qué pasa si sumamos dos perros?
    def __add__(self, otro):
        # En este caso, sumaremos sus edades
        return self.edad + otro.edad

# --- LA FUNCIÓN MÁGICA EN ACCIÓN ---
perro1 = Perro("Chocolo", 3)
perro2 = Perro("Kaiser", 5)

# 1. Comparación automática (llama a __gt__ por detrás)
if perro2 > perro1:
    print(f"{perro2.nombre} es más viejo que {perro1.nombre}")

# 2. Suma de objetos (llama a __add__ por detrás)
edad_total = perro1 + perro2
print(f"La suma de sus edades es: {edad_total}")