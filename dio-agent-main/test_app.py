import sqlite3
import tempfile
import unittest
from pathlib import Path

import agent.app as app


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "usuarios.db"
        conexao = sqlite3.connect(self.database_path)
        try:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT UNIQUE, password TEXT NOT NULL)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("aluna", app.gerar_hash_senha("senha-correta")),
            )
            conexao.commit()
        finally:
            conexao.close()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_aceita_senha_correta(self):
        self.assertEqual(
            app.fazer_login("aluna", "senha-correta", self.database_path),
            "Acesso Permitido!",
        )

    def test_rejeita_senha_incorreta(self):
        self.assertEqual(
            app.fazer_login("aluna", "senha-incorreta", self.database_path),
            "Acesso Negado.",
        )

    def test_rejeita_entrada_como_usuario_sem_alterar_consulta(self):
        self.assertEqual(
            app.fazer_login("aluna'", "qualquer", self.database_path),
            "Acesso Negado.",
        )


if __name__ == "__main__":
    unittest.main()
