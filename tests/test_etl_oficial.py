import unittest

import pandas as pd

from etl.processar_despesas_oficiais import converter_valor_brasileiro


class TestEtlOficial(unittest.TestCase):
    def test_converte_valor_brasileiro_para_float(self):
        valores = pd.Series(["1.234,56", "0,00", "-10,50"])

        resultado = converter_valor_brasileiro(valores)

        self.assertEqual(resultado.iloc[0], 1234.56)
        self.assertEqual(resultado.iloc[1], 0)
        self.assertEqual(resultado.iloc[2], -10.50)


if __name__ == "__main__":
    unittest.main()
