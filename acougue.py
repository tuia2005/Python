import sqlite3
from datetime import datetime

# Conecta (ou cria) o banco de dados
conn = sqlite3.connect("açougue.db")
cursor = conn.cursor()

# Cria a tabela se não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    data_compra TEXT NOT NULL,
    valor_gasto REAL NOT NULL
)
""")
conn.commit()

def cadastrar_venda():
    nome = input("Nome do cliente: ")
    data = input("Data da compra (dd/mm/aaaa) ou deixe em branco para hoje: ")
    if not data:
        data = datetime.now().strftime("%d/%m/%Y")
    valor = float(input("Valor gasto (em R$): "))

    cursor.execute("INSERT INTO vendas (nome, data_compra, valor_gasto) VALUES (?, ?, ?)", (nome, data, valor))
    conn.commit()
    print("✅ Venda cadastrada com sucesso!")

def listar_vendas():
    cursor.execute("SELECT * FROM vendas")
    vendas = cursor.fetchall()
    print("\n📋 Lista de Vendas:")
    for venda in vendas:
        print(f"ID: {venda[0]} | Nome: {venda[1]} | Data: {venda[2]} | Valor: R${venda[3]:.2f}")

def menu():
    while True:
        print("\n==== SISTEMA DO AÇOUGUE ====")
        print("1. Cadastrar nova venda")
        print("2. Listar todas as vendas")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_venda()
        elif opcao == "2":
            listar_vendas()
        elif opcao == "3":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()
conn.close()
