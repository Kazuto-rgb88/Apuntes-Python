from pathlib import Path
from time import ctime

archivo = Path("archivos/archivo_prueba.txt")
# archivo.exists()
# archivo.rename()
# archivo.unlink() para eliminar el archivo
# print(archivo.stat()) esto sirve para ver las estadísticas

print("acceso", ctime(archivo.stat().st_atime))
print("creación", ctime(archivo.stat().st_ctime))
print("modificación", ctime(archivo.stat().st_mtime))