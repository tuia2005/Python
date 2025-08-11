mediaconsumo = input ("Digite a media de consumo ")        

print (f"Sua media de consumo é {mediaconsumo} ")

tempomedio = input ("digite o tempo medio do equipamento ligado")

print (f"suas lamapadas ficam ligadas por {tempomedio} ")

diasdeconsumo = input ("digite a quantidade de dias que o equipamento ficou ligado  ")  

print (f"suas lamapadas ficaram ligadas por {diasdeconsumo} dias que")

preçokwh = float(input ("Digite o custo por kw/h")) 

print (f"voce paga{preçokwh} reais")

quantidadedelamapadas = input ("Digite a quantidade de lampadas")

print (f"Voce tem {quantidadedelamapadas} lampadas")

gastomensal = (mediaconsumo * tempomedio * diasdeconsumo * preçokwh * quantidadedelamapadas)

print (f"Voce gastou {gastomensal} reais")