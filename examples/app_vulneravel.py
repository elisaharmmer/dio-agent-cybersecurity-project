# app_vulneravel.py
# EXEMPLO DE LABORATÓRIO — este arquivo contém uma falha PROPOSITAL de
# SQL Injection, para o GuardAI encontrar, explicar e corrigir.
# NÃO use este padrão em produção.

import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("exemplo.db")
    cursor = conn.cursor()

    # VULNERÁVEL: a entrada do usuário é concatenada direto na query.
    # Isso permite que alguém digite algo como  ' OR '1'='1  e burle o login.
    query = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    cursor.execute(query)
    resultado = cursor.fetchone()

    conn.close()
    return resultado


if __name__ == "__main__":
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Acesso liberado" if login(u, s) else "Credenciais inválidas")
