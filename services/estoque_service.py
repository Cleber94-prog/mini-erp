def buscar_produto(nome):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", (f"%{nome}%",))
    resultados = cursor.fetchall()

    conn.close()
    return resultados

from database.db import conectar

def editar_produto(id, nome, preco, quantidade):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE produtos
        SET nome = ?, preco = ?, quantidade = ?
        WHERE id = ?
    """, (nome, preco, quantidade, id))

    conn.commit()
    conn.close()

def deletar_produto(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    from database.db import conectar

def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    conn.close()
    return produtos
