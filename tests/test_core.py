import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from caixa_virada import avaliar

CARTEIRA = [
    {"nome": "Loja A", "recebido_dezembro": 10000,
     "auferido_dezembro": 14000, "a_receber": 4000},
    {"nome": "Serviço B", "recebido_dezembro": 5000,
     "auferido_dezembro": 5000, "a_receber": 0},
]


class TestCaixa(unittest.TestCase):
    def test_transicao(self):
        r = avaliar({"clientes": CARTEIRA})
        self.assertEqual(r["total_transicao"], 4000.0)
        self.assertIn("transição", r["linhas"][0]["conferir"])

    def test_sem_saldo(self):
        r = avaliar({"clientes": CARTEIRA})
        self.assertIn("Sem saldo", r["linhas"][1]["conferir"])

    def test_vazio_e_invalido(self):
        self.assertTrue(avaliar({"clientes": []})["vazio"])
        self.assertFalse(avaliar({"clientes": [{"a_receber": -1}]})["ok"])
        self.assertFalse(avaliar({"clientes": [{"a_receber": "x"}]})["ok"])
