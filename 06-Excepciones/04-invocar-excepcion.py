def division(n = 0):
    if n == 0
    return ZeroDivisionError("no se puede diviridr por 0")
    return 5/2

try:
    division()
except ZeroDivisionError as e:
    print(e)