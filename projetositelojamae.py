class GerenciadorDeProdutos:
    def __init__(self):
        self.produtos = {}

    def cadastrar_produto(self, nome, preco, fabricante, acabamento, tamanho, formato):
        if nome in self.produtos:
            print(f"O produto '{nome}' já está cadastrado!")
        else:
            self.produtos[nome] = {
                "preco": preco,
                "fabricante": fabricante,
                "acabamento": acabamento,
                "tamanho": tamanho,
                "formato": formato,
                "vendido": False,
            }
            print(f"Produto '{nome}' cadastrado com sucesso!")

    def verificar_produto(self, nome):
        if nome in self.produtos:
            produto = self.produtos[nome]
            status = "vendido" if produto["vendido"] else "disponível"
            print(f"Produto encontrado: {nome}")
            print(f"  Preço: R${produto['preco']:.2f}")
            print(f"  Fabricante: {produto['fabricante']}")
            print(f"  Acabamento: {produto['acabamento']}")
            print(f"  Tamanho: {produto['tamanho']}")
            print(f"  Formato: {produto['formato']}")
            print(f"  Status: {status}")
        else:
            print(f"O produto '{nome}' não foi encontrado.")

    def marcar_como_vendido(self, nome):
        if nome in self.produtos:
            if self.produtos[nome]["vendido"]:
                print(f"O produto '{nome}' já foi vendido.")
            else:
                self.produtos[nome]["vendido"] = True
                print(f"Produto '{nome}' marcado como vendido.")
        else:
            print(f"O produto '{nome}' não foi encontrado.")

    def deletar_produto(self, nome):
        if nome in self.produtos:
            del self.produtos[nome]
            print(f"Produto '{nome}' deletado com sucesso.")
        else:
            print(f"O produto '{nome}' não foi encontrado.")

    def listar_produtos(self):
        if not self.produtos:
            print("Nenhum produto cadastrado.")
        else:
            print("Produtos cadastrados:")
            for nome, info in self.produtos.items():
                status = "vendido" if info["vendido"] else "disponível"
                print(f"Nome: {nome}")
                print(f"  Preço: R${info['preco']:.2f}")
                print(f"  Fabricante: {info['fabricante']}")
                print(f"  Acabamento: {info['acabamento']}")
                print(f"  Tamanho: {info['tamanho']}")
                print(f"  Formato: {info['formato']}")
                print(f"  Status: {status}")
                print("-" * 40)


class SistemaDeLogin:
    def __init__(self):
        self.usuario = "admin"
        self.senha = "1234"

    def autenticar(self):
        print("Bem-vindo ao Sistema de Gerenciamento de Produtos!")
        tentativas = 3
        while tentativas > 0:
            usuario = input("Usuário: ")
            senha = input("Senha: ")
            if usuario == self.usuario and senha == self.senha:
                print("Login realizado com sucesso!")
                return True
            else:
                tentativas -= 1
                print(f"Credenciais incorretas. Tentativas restantes: {tentativas}")
        print("Número máximo de tentativas excedido. Acesso negado.")
        return False


# Início do programa
sistema_login = SistemaDeLogin()

if sistema_login.autenticar():
    gerenciador = GerenciadorDeProdutos()

    while True:
        print("\n--- Menu ---")
        print("1. Cadastrar Produto")
        print("2. Verificar Produto")
        print("3. Marcar Produto como Vendido")
        print("4. Deletar Produto")
        print("5. Listar Produtos")
        print("6. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do produto: ")
            try:
                preco = float(input("Digite o preço do produto: "))
                fabricante = input("Digite o fabricante do produto: ")
                acabamento = input("Digite o acabamento do produto: ")
                tamanho = input("Digite o tamanho do produto: ")
                formato = input("Digite o formato do produto: ")
                gerenciador.cadastrar_produto(nome, preco, fabricante, acabamento, tamanho, formato)
            except ValueError:
                print("Preço inválido. Tente novamente.")
        elif opcao == "2":
            nome = input("Digite o nome do produto: ")
            gerenciador.verificar_produto(nome)
        elif opcao == "3":
            nome = input("Digite o nome do produto: ")
            gerenciador.marcar_como_vendido(nome)
        elif opcao == "4":
            nome = input("Digite o nome do produto a ser deletado: ")
            gerenciador.deletar_produto(nome)
        elif opcao == "5":
            gerenciador.listar_produtos()
        elif opcao == "6":  
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
