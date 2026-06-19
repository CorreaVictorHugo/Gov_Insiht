from pathlib import Path
import json
import sys

import requests


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw" / "api"

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from automation.config import PORTAL_TRANSPARENCIA_API_URL, obter_headers_api


def consultar_endpoint(endpoint: str, parametros: dict, nome_saida: str) -> Path:
    # Consulta um endpoint da API oficial e salva a resposta bruta em JSON.
    headers = obter_headers_api()

    if not headers:
        raise ValueError(
            "Configure a variavel de ambiente PORTAL_TRANSPARENCIA_API_KEY "
            "antes de consultar a API oficial."
        )

    url = f"{PORTAL_TRANSPARENCIA_API_URL}/{endpoint.lstrip('/')}"
    resposta = requests.get(url, headers=headers, params=parametros, timeout=30)
    resposta.raise_for_status()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    caminho_saida = RAW_DIR / nome_saida
    caminho_saida.write_text(
        json.dumps(resposta.json(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return caminho_saida


if __name__ == "__main__":
    print(
        "Script base criado. Informe endpoint, parametros e nome de saida "
        "usando a funcao consultar_endpoint()."
    )
