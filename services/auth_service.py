from database.db import conectar

def login(username, senha):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE username = ? AND senha = ?",
        (username, senha)
    )

    user = cursor.fetchone()
    conn.close()

    return user
