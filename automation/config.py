import os

from dotenv import load_dotenv


load_dotenv()

PORTAL_TRANSPARENCIA_API_URL = "https://api.portaldatransparencia.gov.br/api-de-dados"
PORTAL_TRANSPARENCIA_API_KEY = os.getenv("PORTAL_TRANSPARENCIA_API_KEY", "")


def obter_headers_api() -> dict:
    # A API do Portal da Transparencia usa a chave no header "chave-api-dados".
    if not PORTAL_TRANSPARENCIA_API_KEY:
        return {}

    return {"chave-api-dados": PORTAL_TRANSPARENCIA_API_KEY}
