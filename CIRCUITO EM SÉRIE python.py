while True:
    num1 = float(input("Digite o primeiro numero: "))
    num2 = float(input("Digite o segundo numero: "))
    num3 = float(input("Digite o terceiro numero: "))

    # Verifica se algum dos números é zero
    if num1 == 0 or num2 == 0 or num3 == 0:
        print("Um dos números é 0. Encerrando o programa.")
        break

    rt = num1 + num2 + num3
    print("Resultado da soma:", rt)

    repetir = input("Deseja repetir? (s/n): ").lower()
    if repetir != 's':
        break
