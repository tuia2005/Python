import sqlite3

conn = sqlite3.connect("dividas.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    nome TEXT PRIMARY KEY,
    valor REAL
)
""")
conn.commit()

def adicionar_pessoa(nome, valor):
    cursor.execute("SELECT nome FROM pessoas WHERE nome = ?", (nome,))
    if cursor.fetchone():
        cursor.execute("UPDATE pessoas SET valor = ? WHERE nome = ?", (valor, nome))
    else:
        cursor.execute("INSERT INTO pessoas (nome, valor) VALUES (?, ?)", (nome, valor))
    conn.commit()

def pagar_divida(nome):
    cursor.execute("SELECT nome FROM pessoas WHERE nome = ?", (nome,))
    if cursor.fetchone():
        cursor.execute("UPDATE pessoas SET valor = 0 WHERE nome = ?", (nome,))
        conn.commit()
        print(f"{nome} pagou a dívida.")
    else:
        print(f"{nome} não encontrado na lista.")

def mostrar_dividas():
    print("\n--- Lista de Dívidas ---")
    cursor.execute("SELECT nome, valor FROM pessoas")
    for nome, valor in cursor.fetchall():
        if valor > 0:
            print(f"{nome} está devendo R$ {valor:.2f}")
        else:
            print(f"{nome} não está devendo nada.")
    print("-------------------------\n")

# Menu
while True:
    print("1. Adicionar pessoa")
    print("2. Registrar pagamento")
    print("3. Mostrar lista de dívidas")
    print("4. Sair")
    
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da pessoa: ").strip().capitalize()
        valor = float(input("Digite o valor da dívida (0 se não deve): "))
        adicionar_pessoa(nome, valor)

    elif opcao == "2":
        nome = input("Digite o nome da pessoa que pagou a dívida: ").strip().capitalize()
        pagar_divida(nome)

    elif opcao == "3":
        mostrar_dividas()

    elif opcao == "4":
        print("Encerrando o programa.")
        break

    else:
        print("Opção inválida. Tente novamente.")

conn.close()
