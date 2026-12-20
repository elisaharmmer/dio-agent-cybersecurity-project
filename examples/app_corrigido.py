# app_corrigido.py
# Versão corrigida do login. A mudança principal é usar CONSULTA PARAMETRIZADA:
# os dados do usuário vão separados do comando SQL, então deixam de ser
# interpretados como código — o que neutraliza o SQL Injection.
#
# Observação: num sistema real, a senha nunca seria comparada em texto puro.
# O correto é guardar um HASH forte com salt (ex.: bcrypt/argon2) e comparar o
# hash. Aqui o foco é só demonstrar a correção do SQL Injection.

import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("exemplo.db")
    cursor = conn.cursor()

    # SEGURO: os valores entram como parâmetros (?), não concatenados.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()

    conn.close()
    return resultado


if __name__ == "__main__":
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Acesso liberado" if login(u, s) else "Credenciais inválidas")
