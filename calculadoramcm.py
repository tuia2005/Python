medida = float(input("digite o valor que quer converter"))

conversao = input("Digite 'cm' para para converter de metros para centimetros ou 'm' para converter de centimetros para metros").lower()

if conversao == 'cm':
    centimetros = medida * 100
    print(f"{medida} metros equivale a {centimetros} centimetros")
else:
    metros = medida / 100
    print(f"{medida} centimetros equivale a {metros} metros")