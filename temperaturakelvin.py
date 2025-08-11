temperatura = float(input("digite a temperatura"))

conversao = input("Digite 'C' para converter par celsius ou 'K' para converter para kelvin: ").upper()

if conversao == 'C':
    celsius = temperatura -273.15
    print(f'a temperatura em celsius é: {celsius}ºC")
          else:
          if conversao == 'K':
          kelvin = temperatura + 273.15
          print(f'a temperatura em kelvin é: {kelvin}ºK')
          else
          print("tipo de conversao invalida. Por favor, escolha 'C' para celsius ou 'K' para kelvin")