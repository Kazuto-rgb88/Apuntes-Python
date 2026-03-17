# 1. Pedimos la temperatura (input siempre devuelve un string/texto)
entrada = input("Ingresa la temperatura en Celsius: ")

# 2. Convertimos el texto a número decimal (float) para poder hacer mates
celsius = float(entrada)

# 3. Realizamos las conversiones usando las fórmulas de Isaac Newton y la ciencia
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15

# 4. Mostramos los resultados (usamos la 'f' antes de las comillas para meter variables)
print(f"Temperatura en Celsius: {celsius}")
print(f"Temperatura en Fahrenheit: {fahrenheit}")
print(f"Temperatura en Kelvin: {kelvin}")