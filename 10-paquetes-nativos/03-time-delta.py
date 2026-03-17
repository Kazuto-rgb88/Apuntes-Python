from datetime import datetime, timedelta

fecha1 = datetime(2026, 2, 1)
fecha2 = datetime(2026, 3, 11)

delta = fecha2 - fecha1
print(delta)
print("días", delta.days)
print("segundos", delta.seconds)
print("microsegundos", delta.microseconds)
print("total_seconds()", delta.total_seconds())