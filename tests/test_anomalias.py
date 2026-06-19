import unittest

import pandas as pd

from anomaly_detection.detectar_anomalias import detectar_anomalias_iqr


class TestDeteccaoAnomalias(unittest.TestCase):
    def test_detecta_valor_acima_do_padrao(self):
        dados = pd.DataFrame({"valor": [10, 11, 12, 13, 14, 500]})

        anomalias, resumo = detectar_anomalias_iqr(dados)

        self.assertEqual(len(anomalias), 1)
        self.assertEqual(anomalias.iloc[0]["valor"], 500)
        self.assertGreater(resumo["limite_superior"], 0)

    def test_retorna_vazio_quando_dataframe_esta_vazio(self):
        anomalias, resumo = detectar_anomalias_iqr(pd.DataFrame())

        self.assertTrue(anomalias.empty)
        self.assertEqual(resumo["iqr"], 0)


if __name__ == "__main__":
    unittest.main()
