# eliminar todos los espacios en blanco de un strin
string = "Hola Mundo, este es mi string"
def quita_espacios(texto):
    return[char for char in texto if char != " "]

sin_espacios = quita_espacios(string)
print(sin_espacios)

# ahora contar con un diccionario cuando se repiten los caracteres de un string

def cuenta_caracteres(lista):
    chars_dict = {}
    for char in lista:
        if char in chars_dict:
            chars_dict[char] += 1
        else:
            chars_dict[char] = 1
    return chars_dict
contados = cuenta_caracteres(sin_espacios)
print(contados)
# ordenar las llaves de un diccionario por el valor que tienen y devolver una
#lista con tuplas
def ordena(dict):
    return sorted(
        dict.items(),
        key=lambda key: key[1] # para tener el resultado al reves se pone un
    )                           # reverse = True,
ordenados = ordena(contados)
print(ordenados)
# de un listado de tupolas devolver las tuplas de mayor valor
def mayores_tuplas(lista):
    maximo = lista[0][1]
    respuesta = {}
    for orden in lista:
        if maximo > orden[1]:
            break
        respuesta[orden[0]] = orden[1]
    return respuesta

mayores = mayores_tuplas(ordenados)

# crear un mensaje que diga que los mayores caracteres que más se repiten son C y D

def crea_mensaje(diccionario):
    mensaje = "Los que más se repiten son: \n"
    for key, valor in diccionario.items():
        mensaje += f"- {key} con {valor} repeticiones \n"
    return mensaje
   
mensaje = crea_mensaje(mayores)
print(mensaje)