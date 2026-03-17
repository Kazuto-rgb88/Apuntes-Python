from collections import deque

fila = [1, 2]
fila.append(3)
fila.append(4)
fila.append(5)

print(fila)
fila.popleft()
print(fila)
if not fila:
    print("la fila está vacía")