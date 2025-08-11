#Oque o código precisa fazer?
#1. cadastrar usuário x
#2. cadastrar produto x
#3. Gerenciar estoque
#4. vendas
#5. lista com as informações


from datetime import datetime

escolha = input("Digite [1] para Login ou [2] para Cadastro: ")

if escolha == "1":
    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")


elif escolha == "2":
    nome = input("Digite o nome: ")
    email = input("Digite o e-mail: ")
    senha = input("Digite a senha: ")


else:
    print("Opção inválida.")

produto = input("Digite o nome do produto: ")
preco = input("Digite o valor do produto: ")
data_compra = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

escolhaestoque = input("Digite [1] para aidiconar um produto ao estoque [2] para remover um produto do estoque [3] para exibir o estoque: ")

if escolhaestoque == "1":
    nomedoproduto = input("Digite o nome do produto: ")
    quantidadeproduto = input("Digite a quantidade do produto: ")

