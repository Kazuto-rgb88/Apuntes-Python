class Perro:
    # Variable de clase: compartida por todas las instancias
    patas = 4
    # Contador de instancias
    numero_perros = 0

    def __init__(self, nombre, edad):
        self.nombre = nombre  # Variable de instancia
        self.edad = edad      # Variable de instancia
        Perro.numero_perros += 1  # Incrementar contador al crear instancia

    def habla(self):
        # Método de instancia: usa self
        print(f"{self.nombre} dice: Guau!")

    @classmethod
    def ladrar(cls):
        # Método de clase: usa cls, no necesita instancia
        print("Los perros ladran: Guau! Guau!")

    @classmethod
    def crear_perro_adulto(cls, nombre):
        # Método de clase como factory: crea y devuelve una instancia
        return cls(nombre, 3)  # Edad por defecto para "adulto"

    @classmethod
    def obtener_numero_perros(cls):
        # Método de clase para acceder a variable de clase
        return cls.numero_perros

# Ejemplo de uso
print("Número de perros inicial:", Perro.obtener_numero_perros())

# Llamar método de clase sin instancia
Perro.ladrar()

# Crear instancias
mi_perro = Perro("Chanchito", 1)
mi_perro2 = Perro("Felipe", 2)

print("Número de perros después de crear 2:", Perro.obtener_numero_perros())

# Usar método de instancia
mi_perro.habla()

# Usar método de clase como factory
perro_adulto = Perro.crear_perro_adulto("Rex")
print(f"Perro adulto creado: {perro_adulto.nombre}, edad: {perro_adulto.edad}")
print("Número total de perros:", Perro.obtener_numero_perros())

# Ejemplo en la vida real/trabajo: Imagina una clase Empleado en una empresa
class Empleado:
    # Variable de clase: beneficio por hora para todos
    beneficio_por_hora = 50

    def __init__(self, nombre, horas_trabajadas):
        self.nombre = nombre
        self.horas_trabajadas = horas_trabajadas

    def calcular_salario(self):
        # Método de instancia: salario basado en horas individuales
        return self.horas_trabajadas * Empleado.beneficio_por_hora

    @classmethod
    def cambiar_beneficio(cls, nuevo_beneficio):
        # Método de clase: cambia el beneficio para todos los empleados
        cls.beneficio_por_hora = nuevo_beneficio
        print(f"Nuevo beneficio por hora: {cls.beneficio_por_hora}")

    @classmethod
    def crear_empleado_tiempo_completo(cls, nombre):
        # Factory method: crea empleado con 40 horas/semana
        return cls(nombre, 40)

# Uso en el trabajo
emp1 = Empleado("Ana", 35)
emp2 = Empleado("Carlos", 40)

print(f"Salario de Ana: {emp1.calcular_salario()}")
print(f"Salario de Carlos: {emp2.calcular_salario()}")

# Cambiar beneficio para todos usando método de clase
Empleado.cambiar_beneficio(60)

print(f"Salario de Ana después del cambio: {emp1.calcular_salario()}")
print(f"Salario de Carlos después del cambio: {emp2.calcular_salario()}")

# Crear empleado tiempo completo
emp3 = Empleado.crear_empleado_tiempo_completo("Luis")
print(f"Empleado tiempo completo: {emp3.nombre}, horas: {emp3.horas_trabajadas}, salario: {emp3.calcular_salario()}")