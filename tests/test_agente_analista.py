import unittest

import pandas as pd

from agents.agente_analista_contratos import calcular_insights, gerar_markdown


class TestAgenteAnalistaContratos(unittest.TestCase):
    def test_calcula_insights_basicos(self):
        dados = pd.DataFrame(
            {
                "fornecedor": ["A", "B", "B"],
                "orgao": ["Orgao 1", "Orgao 2", "Orgao 2"],
                "valor_contrato": [100.0, 200.0, 300.0],
            }
        )

        insights = calcular_insights(dados)

        self.assertEqual(insights["total_contratos"], 3)
        self.assertEqual(insights["total_fornecedores"], 2)
        self.assertEqual(insights["valor_total"], 600.0)

    def test_gera_markdown_com_resumo(self):
        dados = pd.DataFrame(
            {
                "fornecedor": ["A"],
                "orgao": ["Orgao 1"],
                "valor_contrato": [100.0],
            }
        )
        insights = calcular_insights(dados)
        markdown = gerar_markdown(insights)

        self.assertIn("# Insights de Contratos Publicos", markdown)
        self.assertIn("Total de contratos analisados", markdown)


if __name__ == "__main__":
    unittest.main()
