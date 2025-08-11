sementes = input("O vegetal possui sementes? (sim/nao):").strip().lower()
flores = input ("o vegetal possui flores (sim/nao):").strip().lower()
reprodução = input ("a reprodução do vegetal depende de agua? (sim/nao):").strip().lower()
frutos = input ("o vegetal possui frutos (sim/nao):").strip().lower()
vaso_condutores = input ("o vegetal possui vaso condutores (sim/nao):").strip().lower()

if sementes == "não" and flores == "nao" and reprodução == "sim" and frutos == "não" and vaso_condutores == "não":
    grupo = "O vegetal é uma briofitas do grupo das criptogramas "
elif sementes == "não" and flores == "nao" and reprodução == "sim" and frutos == "não" and vaso_condutores == "sim":
    grupo = "O vegetal é uma pteridofitas do grupo das criptogramas "
elif sementes == "sim" and flores == "sim" and reprodução == "não" and frutos == "não" and vaso_condutores == "sim":
    grupo = "O vegetal é uma gimiosperma do grupo das Fenerogramas "
elif sementes == "sim" and flores == "sim" and reprodução == "não" and frutos == "sim" and vaso_condutores == "sim":
    grupo = "O vegetal é uma angioesperma do grupo das fenerogramas "
else:
    grupo = "Vegetal desconhecido!"

print(grupo)
