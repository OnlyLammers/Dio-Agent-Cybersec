import sqlite3

DB = ":memory:"

def criar_banco():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES (?, ?)", ("admin", "senha-do-lab"))
    conn.commit()
    return conn

def login(conn, usuario, senha):
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cur = conn.execute(consulta, (usuario, senha))
    return cur.fetchone() is not None

if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, usuario, senha) else "Login negado")