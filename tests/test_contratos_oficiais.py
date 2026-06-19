import unittest

import pandas as pd

from etl.processar_contratos_oficiais import transformar_contratos_oficiais


class TestContratosOficiais(unittest.TestCase):
    def test_transforma_layout_oficial_simulado(self):
        bruto = pd.DataFrame(
            {
                "Nome Órgão": ["Orgao Oficial"],
                "Nome Fornecedor": ["Fornecedor Oficial"],
                "CNPJ Fornecedor": ["00.000.000/0001-00"],
                "Modalidade": ["Pregao"],
                "Objeto": ["Servico publico"],
                "UF": ["DF"],
                "Valor Contrato": ["1.234,56"],
                "Situação": ["Vigente"],
                "Data Assinatura": ["15/01/2026"],
            }
        )

        tratado = transformar_contratos_oficiais(bruto)

        self.assertEqual(len(tratado), 1)
        self.assertEqual(tratado.iloc[0]["orgao"], "Orgao Oficial")
        self.assertEqual(tratado.iloc[0]["fornecedor"], "Fornecedor Oficial")
        self.assertEqual(tratado.iloc[0]["valor_contrato"], 1234.56)
        self.assertEqual(tratado.iloc[0]["ano"], 2026)
        self.assertEqual(tratado.iloc[0]["mes"], 1)


if __name__ == "__main__":
    unittest.main()
