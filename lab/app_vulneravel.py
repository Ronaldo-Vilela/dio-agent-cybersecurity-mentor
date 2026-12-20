"""
LABORATÓRIO EDUCACIONAL DE APPSEC — VERSÃO INTENCIONALMENTE VULNERÁVEL.

AVISO: Este arquivo existe exclusivamente para estudo defensivo e demonstração
local de SQL Injection com banco SQLite em memória. Nunca utilize este padrão
em aplicações reais.
"""

import sqlite3


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com usuários fictícios de laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        [
            ("admin", "S3nhaForteDoLab!2026", "admin"),
            ("estudante", "dio123456", "user"),
        ],
    )
    conn.commit()
    return conn


def autenticar_usuario_vulneravel(
    conn: sqlite3.Connection, username: str, password: str
) -> tuple | None:
    """
    Autentica o usuário montando a query SQL por concatenação direta.

    VULNERABILIDADE INTENCIONAL:
    A entrada do usuário é interpolada diretamente na instrução SQL, permitindo
    que caracteres de controle alterem a lógica da consulta (SQL Injection).
    """
    cursor = conn.cursor()
    query = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login de Laboratório (VERSÃO VULNERÁVEL) ===")
    username = input("Usuário: ")
    password = input("Senha: ")

    usuario = autenticar_usuario_vulneravel(conn, username, password)
    if usuario:
        print(f"Acesso concedido para '{usuario[1]}' (perfil: {usuario[2]}).")
    else:
        print("Credenciais inválidas.")


if __name__ == "__main__":
    main()
