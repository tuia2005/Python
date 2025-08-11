ano = int(input("Digite o ano que deseja descobrir: "))

sigla = input("Digite 'a.c' para antes de Cristo e 'd.c' para depois de Cristo:").lower()

if sigla == 'a.c':
  ano_aj = -ano
else:
  ano_aj = ano

if ano_aj < -4000:
  era = "Pré-história"
elif -4000 <= ano_aj <= 476:
  era = "Antiguidade"
elif 476 < ano_aj <= 1453:
  era = "Idade Média"
elif 1453 < ano_aj <= 1789:
  era = "Idade Moderna"
elif ano_aj > 1789:
  era = "Idade Contemporânea"
else:
  era = "Ano inválido"

print(f"O ano {ano} {sigla} pertence ao período: {era}")
