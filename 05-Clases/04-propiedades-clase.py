class Perro:
    # Variable de clase: compartida por todas las instancias
    patas = 4

    def __init__(self, nombre, edad):
        self.nombre = nombre  # Variable de instancia
        self.edad = edad      # Variable de instancia

    def habla(self):
        print(f"{self.nombre} dice: Guau!")

# Crear instancias
mi_perro = Perro("Chanchito", 1)
mi_perro2 = Perro("Felipe", 1)

print("Antes de cambiar la variable de clase:")
print(f"Perro.patas: {Perro.patas}")
print(f"mi_perro.patas: {mi_perro.patas}")
print(f"mi_perro2.patas: {mi_perro2.patas}")

# Cambiar la variable de clase
Perro.patas = 3

print("\nDespués de cambiar la variable de clase:")
print(f"Perro.patas: {Perro.patas}")
print(f"mi_perro.patas: {mi_perro.patas}")
print(f"mi_perro2.patas: {mi_perro2.patas}")

# Ahora, ejemplo con @property (propiedades computadas)
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad  # Atributo privado (convención)

    @property
    def edad(self):
        """Propiedad que devuelve la edad."""
        return self._edad

    @edad.setter
    def edad(self, valor):
        """Setter para validar la edad."""
        if valor < 0:
            raise ValueError("La edad no puede ser negativa")
        self._edad = valor

    @property
    def es_adulto(self):
        """Propiedad computada: True si es mayor de 18."""
        return self._edad >= 18

# Usar la clase Persona
persona = Persona("Ana", 25)
print(f"\nNombre: {persona.nombre}")
print(f"Edad: {persona.edad}")  # Usa @property
print(f"Es adulto: {persona.es_adulto}")  # Propiedad computada

persona.edad = 30  # Usa el setter
print(f"Nueva edad: {persona.edad}")

# Intentar edad negativa (lanzará error)
try:
    persona.edad = -5
except ValueError as e:
    print(f"Error: {e}")