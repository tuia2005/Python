rendamensal = float(input("Digite o valor da sia renda mensal (ja descontado o INSS): "))

if rendamensal <= 1903.98:
    imposto = 0
    print("o valor do imposoto de renda mensal é: R$0,00 esta na faixa de isenção ")
elif 1903.99 <= rendamensal <=2826.65:
    imposto = round(((rendamensal * 0.075) - 142.80),2)
    print(f"o valor do imposoto de renda mensal é {imposto}")
elif 2826.66 <= rendamensal <=3751.05:
    imposto = round(((rendamensal * 0.15) - 354.80),2)
    print(f"o valor do imposoto de renda mensal é {imposto}")
elif 3751.06 <= rendamensal <=4664.68:
    imposto = round(((rendamensal * 0.225) - 636.13),2)
    print(f"o valor do imposoto de renda mensal é {imposto}")
else:
    imposto = round(((rendamensal * 0.275) - 869.36),2)
    print(f"o valor do imposoto de renda mensal é {imposto}")   