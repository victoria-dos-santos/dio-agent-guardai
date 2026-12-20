import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

_ITERACOES_PBKDF2 = 600_000
_ITERACOES_MINIMAS = 100_000
_ITERACOES_MAXIMAS = 1_000_000
_TAMANHO_SAL = 16
_TAMANHO_HASH = 32


def gerar_hash_senha(senha: str) -> str:
    """Gera hash PBKDF2 para armazenar no campo password da tabela usuarios."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    sal = secrets.token_bytes(_TAMANHO_SAL)
    hash_derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, _ITERACOES_PBKDF2
    )
    return (
        f"pbkdf2_sha256${_ITERACOES_PBKDF2}"
        f"${sal.hex()}${hash_derivado.hex()}"
    )


def _verificar_hash_senha(senha: str, hash_armazenado: str) -> bool:
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_texto, sal_texto, hash_texto = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        sal = bytes.fromhex(sal_texto)
        hash_esperado = bytes.fromhex(hash_texto)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or not _ITERACOES_MINIMAS <= iteracoes <= _ITERACOES_MAXIMAS
        or len(sal) != _TAMANHO_SAL
        or len(hash_esperado) != _TAMANHO_HASH
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, iteracoes
    )
    return hmac.compare_digest(hash_esperado, hash_calculado)


def fazer_login(
    usuario: str,
    senha: str,
    caminho_banco: str | Path = "banco_de_dados.db",
) -> str:
    """Autentica usando consulta parametrizada e hash de senha PBKDF2."""
    acesso_negado = "Acesso Negado."
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return acesso_negado

    with closing(sqlite3.connect(caminho_banco)) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()

    if resultado and _verificar_hash_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return acesso_negado
