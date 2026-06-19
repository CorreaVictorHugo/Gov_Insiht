import unittest

from etl.processar_contratos_api import transformar_contratos_api


class TestContratosApi(unittest.TestCase):
    def test_transforma_resposta_api(self):
        registros = [
            {
                "numero": "1/2026",
                "objeto": "Servico de dados",
                "numeroProcesso": "123",
                "situacaoContrato": "Ativo",
                "modalidadeCompra": "Pregao",
                "dataAssinatura": "2026-01-15",
                "dataInicioVigencia": "2026-01-20",
                "dataFimVigencia": "2027-01-20",
                "valorInicialCompra": 1000.0,
                "valorFinalCompra": 1500.0,
                "fornecedor": {
                    "nome": "Fornecedor API",
                    "cpfCnpj": "00.000.000/0001-00",
                },
                "unidadeGestora": {
                    "orgaoVinculado": {"nome": "Orgao API"},
                    "municipio": {"uf": {"sigla": "DF"}},
                },
            }
        ]

        dados = transformar_contratos_api(registros)

        self.assertEqual(len(dados), 1)
        self.assertEqual(dados.iloc[0]["orgao"], "Orgao API")
        self.assertEqual(dados.iloc[0]["fornecedor"], "Fornecedor API")
        self.assertEqual(dados.iloc[0]["valor_contrato"], 1500.0)
        self.assertEqual(dados.iloc[0]["ano"], 2026)


if __name__ == "__main__":
    unittest.main()
