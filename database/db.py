import sqlite3

def conectar():
    return sqlite3.connect("mini_erp.db")

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    # Tabela usuários
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        senha TEXT
    )
    """)

    # Tabela produtos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        preco REAL,
        quantidade INTEGER
    )
    """)

    conn.commit()
    conn.close()
    