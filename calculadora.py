from time import sleep

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

def menu():
    print('-' * 40)
    print('CALCULADORA INTERATIVA'.center(40))
    print('1 - Somar')
    print('2 - Subtrair')
    print('3 - Multiplicar')
    print('4 - Dividir')
    print('0 - Sair')
    print('-' * 40)


while True:
    menu()
    try:
        opc = int(input('Escolha uma opção (0 a 4): '))
    except (ValueError, TypeError):
        print('ERRO: por favor digite um número válido.')
        continue

    if opc == 0:
        print('Volte sempre!')
        break

    if opc in [1, 2, 3, 4]:
        try:
            n1 = float(input('Digite o primeiro número: '))
            n2 = float(input('Digite o segundo número: '))
        except ValueError:
            print('ERRO: digite apenas números!')
            continue

        if opc == 1:
            resultado = somar(n1, n2)
        elif opc == 2:
            resultado = subtrair(n1, n2)
        elif opc == 3:
            resultado = multiplicar(n1, n2)
        elif opc == 4:
            resultado = dividir(n1, n2)

        print(f'O resultado é: {resultado}')
        sleep(1)

    else:
        print('Opção inválida. Tente novamente.')
