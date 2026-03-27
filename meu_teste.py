def soma (a,b):
    return a + b

def Sub (a,b):
    return a - b

def Multi (a,b):
    return a * b

def main():
    x = int(input("X "))
    y = int(input("Y "))
    s = soma (x, y)
    print(f'Soma alterada = {s}')
    print(f'Subtração = {Sub(x, y)}')
    print(f'Multiplicação = {Multi(x, y)}')

main()