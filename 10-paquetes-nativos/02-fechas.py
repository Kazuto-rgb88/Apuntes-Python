# import time

# print(time.time()) esto imprime los segundos desde 1 de enero de 1970

from datetime import datetime

fecha = datetime(2026, 3, 10)
fecha2 = datetime(2026, 2, 28)

ahora = datetime.now()

fechaStr = datetime.strptime("2026-03-10", "%Y-%m-%d")

print(fecha.strftime("%Y.%m.%d"))
print(fecha > fecha2)

print(
    fecha.year,
    fecha.month,
    fecha.day,
    fecha.hour,
    fecha.minute,
)