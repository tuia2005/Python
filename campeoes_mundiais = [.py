campeoes_mundiais = [
    "1930 - Uruguai", "1934 - Itália", "1938 - Itália",
    "1950 - Uruguai", "1954 - Alemanha Ocidental",
    "1958 - Brasil", "1962 - Brasil", "1966 - Inglaterra",
    "1970 - Brasil", "1974 - Alemanha Ocidental",
    "1978 - Argentina", "1982 - Itália",
    "1986 - Argentina", "1990 - Alemanha Ocidental",
    "1994 - Brasil", "1998 - França",
    "2002 - Brasil", "2006 - Itália",
    "2010 - Espanha", "2014 - Alemanha",
    "2018 - França", "2022 - Argentina"
]

timeconsulta = input("Digite o nome de time para verificar quantas vezes ele foi campeão: ")

timeconsulta = timeconsultnormalizado = timeconsulta.strip().capitalize()

numerotitulos = 0

for campeao in campeoes_mundiais:
    ano, time = campeao.split (" - ")
    if time == timeconsultnormalizado:
        numerotitulos += 1

if numerotitulos > 0:
    print(f"O time {timeconsultnormalizado} foi campeão {numerotitulos} vezes.")
else:
    print(f"O time {timeconsultnormalizado} não foi campeão em nenhuma das edições.")