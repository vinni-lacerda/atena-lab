import sqlite3
import unittest
from contextlib import closing

from atena_lab.db import connect


class SQLiteTest(unittest.TestCase):
    def test_conexao_habilita_chaves_estrangeiras_e_colunas_nomeadas(self):
        with closing(connect(":memory:")) as connection:
            row = connection.execute("PRAGMA foreign_keys").fetchone()
            self.assertIsInstance(row, sqlite3.Row)
            self.assertEqual(row["foreign_keys"], 1)
