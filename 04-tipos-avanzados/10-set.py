# set significa grupo o conjunto, como los objetos en JavaScript
primer = {1, 1, 2, 2, 3, 3, 4, 4}
primer.add(5)
primer.remove(1)

print(primer)

segundo = [3, 4, 5, 6]
segundo = set(segundo)

print(primer | segundo)
print(primer & segundo)
print(primer - segundo)
print(primer ^ segundo)