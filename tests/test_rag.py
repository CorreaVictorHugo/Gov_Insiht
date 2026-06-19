import unittest

from rag.busca_documentos import responder_com_documentos


class TestRagDocumentos(unittest.TestCase):
    def test_recupera_trechos_para_pergunta_conhecida(self):
        resultado = responder_com_documentos("o que e dispensa de licitacao?")

        self.assertTrue(resultado["trechos"])
        self.assertIn("documentos locais", resultado["resposta"])


if __name__ == "__main__":
    unittest.main()
