from database.db import criar_tabelas
from services.auth_service import login


print("=== LOGIN ===")

username = input("Usuário: ")
senha = input("Senha: ")

user = login(username, senha)

if not user:
    print("Login inválido!")
    exit()

print("Login realizado com sucesso!")

from database.db import criar_tabelas
criar_tabelas()

from services.estoque_service import editar_produto, deletar_produto, buscar_produto

while True:
    print("\n--- MINI ERP ---")
    print("6 - Buscar Produto")
    print("7 - Editar Produto")
    print("8 - Deletar Produto")

    op = input("Escolha: ")

    if op == "6":
        nome = input("Nome do produto: ")
        resultados = buscar_produto(nome)
        for r in resultados:
            print(r)

    elif op == "7":
        id = int(input("ID: "))
        nome = input("Novo nome: ")
        preco = float(input("Novo preço: "))
        qtd = int(input("Nova quantidade: "))
        editar_produto(id, nome, preco, qtd)
        print("Produto atualizado!")

    elif op == "8":
        id = int(input("ID: "))
        deletar_produto(id)
        print("Produto deletado!")

    elif op == "0":
        break

from database.db import conectar

def criar_usuario():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO usuarios (username, senha) VALUES (?, ?)",
        ("admin", "123")
    )

    conn.commit()
    conn.close()

criar_usuario()

