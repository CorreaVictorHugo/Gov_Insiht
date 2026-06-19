import unittest

import pandas as pd

from dashboard.contratos import calcular_kpis_contratos
from etl.processar_contratos import transformar_contratos


class TestContratos(unittest.TestCase):
    def test_calcula_fornecedor_lider(self):
        dados = pd.DataFrame(
            {
                "fornecedor": ["A", "B", "B"],
                "orgao": ["Orgao 1", "Orgao 2", "Orgao 2"],
                "valor_contrato": [100.0, 200.0, 300.0],
            }
        )

        kpis = calcular_kpis_contratos(dados)

        self.assertEqual(kpis["fornecedor_lider"], "B")
        self.assertEqual(kpis["valor_fornecedor_lider"], 500.0)

    def test_transforma_contratos_cria_periodo(self):
        bruto = pd.DataFrame(
            {
                "ano": [2026],
                "mes": [1],
                "orgao": ["Orgao"],
                "fornecedor": ["Fornecedor"],
                "cnpj": ["00.000.000/0001-00"],
                "modalidade": ["Pregao"],
                "objeto": ["Servico"],
                "uf": ["DF"],
                "valor_contrato": ["1000.50"],
                "situacao": ["Vigente"],
            }
        )

        tratado = transformar_contratos(bruto)

        self.assertEqual(len(tratado), 1)
        self.assertIn("periodo", tratado.columns)
        self.assertEqual(tratado.iloc[0]["valor_contrato"], 1000.50)


if __name__ == "__main__":
    unittest.main()
