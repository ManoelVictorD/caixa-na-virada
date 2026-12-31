import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from automacao import processar


class TestAutomacao(unittest.TestCase):
    def test_csv(self):
        csv = ("nome,recebido_dezembro,auferido_dezembro,a_receber\n"
               "Loja A,10000,14000,4000\n")
        self.assertEqual(processar(csv)["total_transicao"], 4000.0)
