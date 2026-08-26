from database.db import conectar

def registrar_venda(cliente_id, produto_id, quantidade):
    conn = conectar()
    cursor = conn.cursor()

    # Buscar preço e estoque atual
    cursor.execute("SELECT preco, quantidade FROM produtos WHERE id = ?", (produto_id,))
    produto = cursor.fetchone()

    if not produto:
        print("Produto não encontrado!")
        return

    preco, estoque = produto

    if quantidade > estoque:
        print("Estoque insuficiente!")
        return

    total = preco * quantidade

    # Registrar venda
    cursor.execute(
        "INSERT INTO vendas (cliente_id, total) VALUES (?, ?)",
        (cliente_id, total)
    )

    # Atualizar estoque
    cursor.execute(
        "UPDATE produtos SET quantidade = ? WHERE id = ?",
        (estoque - quantidade, produto_id)
    )

    conn.commit()
    conn.close()

    print("Venda realizada com sucesso!")