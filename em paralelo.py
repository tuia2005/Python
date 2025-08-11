while True:
    num1 = float(input("Digite o primeiro numero: "))
    num2 = float(input("Digite o segundo numero: "))
    num3 = float(input("Digite o terceiro numero: "))

    if num1 == 0 or num2 == 0 or num3 == 0:
        print("Um dos números é 0. Encerrando o programa.")
        break

    rt = 1 / ((1 / num1) + (1 / num2) + (1 / num3))
    print("Resultado da soma:", rt)

    repetir = input("Deseja repetir? (s/n): ").lower()
    if repetir != 's':
        break
