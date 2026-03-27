def soma (a,b):
    return a + b

def Sub (a,b):
    return a - b

def main():
    x = int(input("X "))
    y = int(input("Y "))
    s = soma (x, y)
    print(f'Soma = {s}')

    x = int(input("X "))
    y = int(input("Y "))
    sb = Sub (x, y) 
    print(f'Subtrair = {sb}')

main()