from pathlib import Path

# 1. ¿Dónde estoy parado?
ruta_actual = Path(".") 
print(f"Estoy en: {ruta_actual.absolute()}")

# 2. Listar archivos que terminan en .py (tus ejercicios)
print("--- Mis scripts de Python ---")
for archivo in ruta_actual.glob("*.py"):
    print(f"Archivo encontrado: {archivo.name}")

# 3. Crear una carpeta nueva para organizar
nueva_carpeta = Path("respaldos_sgc")
if not nueva_carpeta.exists():
    nueva_carpeta.mkdir()
    print("Carpeta creada para el sistema de mi madre.")

# 4. Saber si un archivo es carpeta o archivo real
archivo_prueba = Path("productos.json")
if archivo_prueba.exists():
    print(f"¿Es un archivo?: {archivo_prueba.is_file()}")
    print(f"Tamaño: {archivo_prueba.stat().st_size} bytes")