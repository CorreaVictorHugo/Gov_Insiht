import unittest

import pandas as pd

from chatbot.perguntas_guiadas import responder_chat_dados, responder_pergunta_guiada
from dashboard.dados import calcular_kpis


class TestChatbotDados(unittest.TestCase):
    def setUp(self):
        self.dados = pd.DataFrame(
            {
                "orgao": ["Orgao A", "Orgao B", "Orgao B"],
                "categoria": ["Saude", "Educacao", "Educacao"],
                "favorecido": ["Unidade 1", "Unidade 2", "Unidade 2"],
                "periodo": pd.to_datetime(["2026-01-01", "2026-01-01", "2026-02-01"]),
                "valor": [100.0, 200.0, 300.0],
            }
        )

    def test_responde_valor_total(self):
        resposta = responder_pergunta_guiada(self.dados, "Qual foi o valor total analisado?")

        self.assertIn("R$ 600.00", resposta)

    def test_interpreta_pergunta_livre_sobre_orgao(self):
        resposta = responder_chat_dados(self.dados, "qual orgao gastou mais?")

        self.assertIn("Orgao B", resposta)

    def test_avisa_quando_nao_entende_pergunta(self):
        resposta = responder_chat_dados(self.dados, "me conte uma historia")

        self.assertIn("Ainda nao consegui interpretar", resposta)

    def test_calcula_orgao_maior_gasto(self):
        kpis = calcular_kpis(self.dados)

        self.assertEqual(kpis["orgao_maior_gasto"], "Orgao B")
        self.assertEqual(kpis["valor_orgao_maior_gasto"], 500.0)


if __name__ == "__main__":
    unittest.main()
