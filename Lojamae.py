import qrcode
import os

class GerenciadorDeProdutos:
    def __init__(self):
        self.produtos = {}
        self.base_url = "https://seusite.com/produtos/"  # Substitua pelo domínio real do seu site

    def cadastrar_produto(self, nome, preco, cor, acabamento_pes, descricao, lado_braco, tipo_item, lape, prazo_entrega, necessita_montagem, necessita_icamento):
        if nome in self.produtos:
            print(f"O produto '{nome}' já está cadastrado!")
        else:
            self.produtos[nome] = {
                "preco": preco,
                "cor": cor,
                "acabamento_pes": acabamento_pes,
                "descricao": descricao,
                "lado_braco": lado_braco,
                "tipo_item": tipo_item,
                "lape": lape,
                "prazo_entrega": prazo_entrega,
                "necessita_montagem": necessita_montagem,
                "necessita_icamento": necessita_icamento,
                "vendido": False
            }
            print(f"Produto '{nome}' cadastrado com sucesso!")

            # Gerar QR Code
            self.gerar_qr_code(nome)

    def gerar_qr_code(self, nome):
        url_produto = f"{self.base_url}{nome.replace(' ', '_')}"  # Substitui espaços no nome por "_"
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(url_produto)
        qr.make(fit=True)

        # Criar a imagem do QR Code
        img = qr.make_image(fill="black", back_color="white")

        # Salvar o QR Code em um arquivo
        if not os.path.exists("qrcodes"):
            os.mkdir("qrcodes")
        arquivo_qr = f"qrcodes/{nome.replace(' ', '_')}.png"
        img.save(arquivo_qr)

        print(f"QR Code gerado para o produto '{nome}'. Arquivo salvo em: {arquivo_qr}")

    def verificar_produto(self, nome):
        if nome in self.produtos:
            self.exibir_detalhes_produto(nome)
        else:
            print(f"O produto '{nome}' não foi encontrado.")

    def exibir_detalhes_produto(self, nome):
        produto = self.produtos[nome]
        status = "vendido" if produto["vendido"] else "disponível"
        print(f"\nProduto: {nome}")
        print(f"Preço: R${produto['preco']:.2f}")
        print(f"Cor: {produto['cor']}")
        print(f"Acabamento dos pés: {produto['acabamento_pes']}")
        print(f"Descrição: {produto['descricao']}")
        print(f"Lado do braço: {produto['lado_braco']}")
        print(f"Tipo de item: {produto['tipo_item']}")
        print(f"Lape: {produto['lape']}")
        print(f"Prazo de entrega: {produto['prazo_entrega']} dias")
        print(f"Necessita montagem: {'Sim' if produto['necessita_montagem'] else 'Não'}")
        print(f"Necessita içamento: {'Sim' if produto['necessita_icamento'] else 'Não'}")
        print(f"Status: {status}")

        qr_code_path = f"qrcodes/{nome.replace(' ', '_')}.png"
        if os.path.exists(qr_code_path):
            print(f"QR Code disponível: {qr_code_path}")
        else:
            print("QR Code não encontrado para este produto.")

    def pesquisar_produtos(self, termo):
        resultados = []
        termo_lower = termo.lower()
        for nome, info in self.produtos.items():
            # Converte todas as informações do produto para strings para verificar
            detalhes = [
                nome.lower(),
                str(info["preco"]),
                info["cor"].lower(),
                info["acabamento_pes"].lower(),
                info["descricao"].lower(),
                info["lado_braco"].lower(),
                info["tipo_item"].lower(),
                info["lape"].lower(),
                str(info["prazo_entrega"]),
                "sim" if info["necessita_montagem"] else "não",
                "sim" if info["necessita_icamento"] else "não",
                "vendido" if info["vendido"] else "disponível"
            ]
            # Verifica se o termo está em qualquer detalhe do produto
            if any(termo_lower in detalhe for detalhe in detalhes):
                resultados.append(nome)

        if resultados:
            print(f"\nForam encontrados {len(resultados)} produto(s) com o termo '{termo}':")
            for nome in resultados:
                self.exibir_detalhes_produto(nome)
        else:
            print(f"Nenhum produto encontrado com o termo '{termo}'.")

    def listar_produtos(self):
        if not self.produtos:
            print("Nenhum produto cadastrado.")
        else:
            print("Produtos cadastrados:")
            for nome, info in self.produtos.items():
                status = "vendido" if info["vendido"] else "disponível"
                print(f"Nome: {nome}, Preço: R${info['preco']:.2f}, Status: {status}")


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
        print("3. Pesquisar Produtos")
        print("4. Listar Produtos")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do produto: ")
            try:
                preco = float(input("Digite o preço do produto: "))
                cor = input("Digite a cor do produto: ")
                acabamento_pes = input("Digite o acabamento dos pés: ")
                descricao = input("Digite a descrição do produto: ")
                lado_braco = input("Digite o lado do braço (esquerdo/direito): ")
                tipo_item = input("Digite o tipo do item: ")
                lape = input("Digite o Lape: ")
                prazo_entrega = input("Digite o prazo de entrega (em dias): ")
                necessita_montagem = input("Necessita montagem? (s/n): ").strip().lower() == 's'
                necessita_icamento = input("Necessita içamento? (s/n): ").strip().lower() == 's'
                gerenciador.cadastrar_produto(
                    nome, preco, cor, acabamento_pes, descricao,
                    lado_braco, tipo_item, lape, prazo_entrega,
                    necessita_montagem, necessita_icamento
                )
            except ValueError:
                print("Entrada inválida. Tente novamente.")
        elif opcao == "2":
            nome = input("Digite o nome do produto: ")
            gerenciador.verificar_produto(nome)
        elif opcao == "3":
            termo = input("Digite o termo de pesquisa: ")
            gerenciador.pesquisar_produtos(termo)
        elif opcao == "4":
            gerenciador.listar_produtos()
        elif opcao == "5":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
