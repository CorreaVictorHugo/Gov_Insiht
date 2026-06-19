import unittest

from automation.coletar_contratos_multiplos_orgaos import ORGAOS_PADRAO
from dashboard.fontes import listar_fontes_projeto


class TestAutomacaoContratos(unittest.TestCase):
    def test_orgaos_padrao_tem_codigos_relevantes(self):
        self.assertIn("26000", ORGAOS_PADRAO)
        self.assertIn("36000", ORGAOS_PADRAO)
        self.assertIn("39000", ORGAOS_PADRAO)

    def test_lista_fontes_do_projeto(self):
        fontes = listar_fontes_projeto()

        self.assertIn("arquivo", fontes.columns)
        self.assertIn("caminho", fontes.columns)
        self.assertGreater(len(fontes), 0)


if __name__ == "__main__":
    unittest.main()
