# path(r"C:\Archivos de Programa\Minecraft")  ewsto es un raw string, para no considerar los \ como ruta de escape
# path("/usr/bin")
# path()
# path.home()
# path("one/__init__.py")

path = Path("Hola-mundo/mi-archivo.py")
path.is_file()
path.is_dir() # en caso sea un directorio
path.exists() # por si existe

print(
    path.name, # nombre del archivo incluyendo su extensión
    path.stem, # nombre del archivo sin su extensión
    path.suffix, # la extensión del archivo
    path.parent, # el directorio padre de donde estamos generando esta ruta de path
    path.absolute() # entrega la ruta completa de donde se encontraría
)

p = path.with_name("Chanchito.exe")
print(p)
p = path.with_suffix("bat")
print(p)
p = path.with_stem("feliz")