"""
LABORATÓRIO EDUCACIONAL DE APPSEC — VERSÃO CORRIGIDA (SEGURA).

Demonstra a mitigação de SQL Injection com consultas parametrizadas (Prepared
Statements) e boas práticas adicionais, como armazenamento de senhas com hash
criptográfico (scrypt + salt) e comparação em tempo constante.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Gera salt aleatório e hash seguro usando scrypt (biblioteca padrão)."""
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32,
    )
    return salt, digest


def verificar_senha(senha_informada: str, salt: bytes, hash_salvo: bytes) -> bool:
    """Compara o hash calculado em tempo constante para evitar timing attacks."""
    _, hash_calculado = gerar_hash_senha(senha_informada, salt=salt)
    return hmac.compare_digest(hash_calculado, hash_salvo)


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com senhas protegidas por hash + salt."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    usuarios_iniciais = [
        ("admin", "S3nhaForteDoLab!2026", "admin"),
        ("estudante", "dio123456", "user"),
    ]
    for username, senha_plana, role in usuarios_iniciais:
        salt, digest = gerar_hash_senha(senha_plana)
        cursor.execute(
            """
            INSERT INTO users (username, password_salt, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (username, salt, digest, role),
        )

    conn.commit()
    return conn


def autenticar_usuario_seguro(
    conn: sqlite3.Connection, username: str, password: str
) -> tuple | None:
    """
    Autentica o usuário com consulta parametrizada e verificação de hash.

    MITIGAÇÃO:
    - O placeholder '?' separa a estrutura da consulta SQL dos dados recebidos.
    - Mesmo entradas contendo aspas ou operadores SQL são tratadas como texto.
    - A senha nunca fica armazenada em texto puro.
    """
    if not username or not password:
        return None

    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, username, password_salt, password_hash, role
        FROM users
        WHERE username = ?
        """,
        (username,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return None

    user_id, db_username, salt, hash_salvo, role = registro
    if verificar_senha(password, salt, hash_salvo):
        return (user_id, db_username, role)
    return None


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login de Laboratório (VERSÃO SEGURA) ===")
    username = input("Usuário: ")
    password = input("Senha: ")

    usuario = autenticar_usuario_seguro(conn, username, password)
    if usuario:
        print(f"Acesso concedido para '{usuario[1]}' (perfil: {usuario[2]}).")
    else:
        print("Credenciais inválidas.")


if __name__ == "__main__":
    main()
