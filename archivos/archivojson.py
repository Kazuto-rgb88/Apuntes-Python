import json
from pathlib import Path

# 1. PREPARAR EL TERRENO (Esto evita el error de carpeta no encontrada)
ruta = Path("archivos/productos.json")
ruta.parent.mkdir(parents=True, exist_ok=True) 

# 2. CREAR LOS DATOS
productos = [
    { "id": 1, "name": "Surfboard" },
    { "id": 2, "name": "Bicicleta" },
    { "id": 3, "name": "Skate" }
]

# 3. ESCRIBIR (Cuidado con el 'write' bien escrito)
data = json.dumps(productos)
ruta.write_text(data, encoding="utf-8")

# 4. LEER
data_leida = ruta.read_text(encoding="utf-8")
productos_leidos = json.loads(data_leida)
print("Leído originalmente:", productos_leidos)

# 5. MODIFICAR Y GUARDAR
productos_leidos[0]["name"] = "Chanchito Feliz"
ruta.write_text(json.dumps(productos_leidos), encoding="utf-8")

print("JSON modificado con éxito.")

# leer json
data = Path("archivos/productos.json").read_text(encoding="utf-8")
productos = json.loads(data)
print(productos)

# modificar json
productos[0]["name"] = "Chanchito Feliz"
Path("archivos/productos.json").write_text(json.dumps(productos))