
import sqlite3
from datetime import datetime

# Conectar (ou criar) o banco
conn = sqlite3.connect("estoque.db")
cursor = conn.cursor()

# Criando tabelas
cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    email TEXT UNIQUE,
    senha TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    preco REAL,
    quantidade INTEGER,
    data_compra TEXT,
    usuario_id INTEGER,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
)
''')
conn.commit()

# Função para login
def login(email, senha):
    cursor.execute("SELECT id FROM usuarios WHERE email = ? AND senha = ?", (email, senha))
    return cursor.fetchone()

# Função para cadastro
def cadastrar_usuario(nome, email, senha):
    try:
        cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", (nome, email, senha))
        conn.commit()
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        print("E-mail já cadastrado.")
        return None

# Adicionar ou atualizar produto
def adicionar_produto(nome, preco, quantidade, usuario_id):
    cursor.execute("SELECT id, quantidade FROM produtos WHERE nome = ? AND usuario_id = ?", (nome, usuario_id))
    produto = cursor.fetchone()
    if produto:
        novo_estoque = produto[1] + quantidade
        cursor.execute("UPDATE produtos SET quantidade = ?, preco = ?, data_compra = ? WHERE id = ?",
                       (novo_estoque, preco, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), produto[0]))
    else:
        cursor.execute("INSERT INTO produtos (nome, preco, quantidade, data_compra, usuario_id) VALUES (?, ?, ?, ?, ?)",
                       (nome, preco, quantidade, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), usuario_id))
    conn.commit()

# Remover produto
def remover_produto(nome, quantidade, usuario_id):
    cursor.execute("SELECT id, quantidade FROM produtos WHERE nome = ? AND usuario_id = ?", (nome, usuario_id))
    produto = cursor.fetchone()
    if produto and produto[1] >= quantidade:
        nova_qtd = produto[1] - quantidade
        cursor.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (nova_qtd, produto[0]))
        conn.commit()
    else:
        print("Estoque insuficiente ou produto inexistente.")

# Exibir estoque
def exibir_estoque(usuario_id):
    cursor.execute("SELECT nome, preco, quantidade, data_compra FROM produtos WHERE usuario_id = ?", (usuario_id,))
    produtos = cursor.fetchall()
    for p in produtos:
        print(f"Produto: {p[0]} | Preço: R${p[1]:.2f} | Quantidade: {p[2]} | Data: {p[3]}")

# Lógica principal
escolha = input("Digite [1] para Login ou [2] para Cadastro: ")

usuario_id = None

if escolha == "1":
    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")
    usuario = login(email, senha)
    if usuario:
        usuario_id = usuario[0]
    else:
        print("Login inválido.")
elif escolha == "2":
    nome = input("Digite o nome: ")
    email = input("Digite o e-mail: ")
    senha = input("Digite a senha: ")
    usuario_id = cadastrar_usuario(nome, email, senha)
else:
    print("Opção inválida.")

# Menu após login/cadastro
if usuario_id:
    escolhaestoque = input("Digite [1] para adicionar produto, [2] para remover produto, [3] para exibir estoque: ")

    if escolhaestoque == "1":
        nome_produto = input("Nome do produto: ")
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade: "))
        adicionar_produto(nome_produto, preco, quantidade, usuario_id)

    elif escolhaestoque == "2":
        nome_produto = input("Nome do produto a remover: ")
        quantidade = int(input("Quantidade a remover: "))
        remover_produto(nome_produto, quantidade, usuario_id)

    elif escolhaestoque == "3":
        exibir_estoque(usuario_id)

    else:
        print("Opção inválida.")

conn.close()
