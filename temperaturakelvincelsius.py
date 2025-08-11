temperatura = float(input("digite a temperatura"))

conversao = input("Digite 'C' para converter par celsius ou 'K' para converter para kelvin: ").upper()

if conversao == 'C':
    celsius = temperatura - 273.15
    print(f"{temperatura} graus Celsius equivale a {celsius} graus Kelvin")
    if conversao == 'K':
        kelvin = temperatura + 273.15
        print(f"{temperatura} graus Celsius equivale a {kelvin} graus Kelvin")