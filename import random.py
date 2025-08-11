import random

numero_apostado = int(input("Digite o numero apostado: "))

numero_sorteado = random.randint(1, 60)

if numero_apostado == numero_sorteado:
    print("Acertou!")
    print(f"O numero sorteado foi {numero_sorteado}")

    
