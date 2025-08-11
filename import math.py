continuar = "S"
while continuar == "S":
    num1 = float(input("Digite o primeiro numero "))
    num2 = float(input("Digite o segundo numero "))
    
    operacao = input("Escolha a operação: +, -, *, /: ")

    if operacao == "+":   resultado = num1 + num2
    elif operacao == "-":
        resultado = num1 - num2
    elif operacao == "*":
        resultado = num1 * num2
    elif operacao == "/":
        resultado = num1 / num2
    else:
        print("Operação inválida.")

    print ("O resultado é: ")
    print (resultado)

    continuar = input("Deseja fazer outro cálculo? S/N: ").strip().upper()





