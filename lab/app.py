"""Login de LABORATORIO, propositalmente VULNERAVEL.

Uso educacional: serve para testar a skill vulnerability-analysis em codigo
proprio. Nao use em producao e nao copie este padrao.
"""
import sqlite3

DB = ":memory:"


def criar_banco():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-do-lab')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # FALHA: o SQL e montado juntando o texto digitado pela pessoa.
    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' "
        "AND senha = '" + senha + "'"
    )
    return conn.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, usuario, senha) else "Login negado")
