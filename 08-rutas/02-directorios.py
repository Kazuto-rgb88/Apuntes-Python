from pathlib import Path

path = Path("directorio")
# path.exists()
# path.mkdir()
# path.rename()
# path.rmdir("Chanchito-feliz")

archivos = [p for p in path.iterdir() if not p.is_dir()]
archivos = [p for p in path.glob("01-*.py")]
archivos = [p for p in path.glob("**/*.py")] # es para buscar todos los archivos con .py
archivos = [p for p in path.rglob("*.py")] # r significa recursive, es lo mismo que la anterior
print(archivos)