import matplotlib.pyplot as plt
from database.db import conectar

conn = conectar()
cursor = conn.cursor()

cursor.execute("SELECT nome, quantidade FROM produtos")
dados = cursor.fetchall()

nomes = [d[0] for d in dados]
quantidades = [d[1] for d in dados]

plt.bar(nomes, quantidades)
plt.title("Estoque de Produtos")
plt.xlabel("Produtos")
plt.ylabel("Quantidade")

plt.show()

import sqlite3

def conectar():
    return sqlite3.connect("mini_erp.db")

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        senha TEXT
    )
    """)

    conn.commit()
    conn.close()
    