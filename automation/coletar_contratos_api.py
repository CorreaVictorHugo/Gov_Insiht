from pathlib import Path
import argparse
import json
import sys

import requests


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw" / "api"

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from automation.config import PORTAL_TRANSPARENCIA_API_URL, obter_headers_api


def coletar_contratos(
    codigo_orgao: str,
    data_inicial: str,
    data_final: str,
    max_paginas: int = 5,
) -> Path:
    # Coleta contratos do Portal da Transparencia por orgao e periodo de vigencia.
    headers = obter_headers_api()
    if not headers:
        raise ValueError("Configure PORTAL_TRANSPARENCIA_API_KEY no arquivo .env.")

    registros = []
    endpoint = f"{PORTAL_TRANSPARENCIA_API_URL}/contratos"

    for pagina in range(1, max_paginas + 1):
        parametros = {
            "codigoOrgao": codigo_orgao,
            "dataInicial": data_inicial,
            "dataFinal": data_final,
            "pagina": pagina,
        }
        resposta = requests.get(endpoint, headers=headers, params=parametros, timeout=30)
        resposta.raise_for_status()
        pagina_dados = resposta.json()

        if not pagina_dados:
            break

        registros.extend(pagina_dados)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    nome_arquivo = (
        f"contratos_{codigo_orgao}_"
        f"{data_inicial.replace('/', '-')}_"
        f"{data_final.replace('/', '-')}.json"
    )
    caminho_saida = RAW_DIR / nome_arquivo
    caminho_saida.write_text(
        json.dumps(registros, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return caminho_saida


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Coleta contratos pela API do Portal da Transparencia.")
    parser.add_argument("--codigo-orgao", default="26000", help="Codigo SIAFI do orgao.")
    parser.add_argument("--data-inicial", default="01/01/2025", help="Data inicial no formato DD/MM/AAAA.")
    parser.add_argument("--data-final", default="31/12/2025", help="Data final no formato DD/MM/AAAA.")
    parser.add_argument("--max-paginas", type=int, default=3, help="Quantidade maxima de paginas consultadas.")
    args = parser.parse_args()

    caminho = coletar_contratos(
        codigo_orgao=args.codigo_orgao,
        data_inicial=args.data_inicial,
        data_final=args.data_final,
        max_paginas=args.max_paginas,
    )
    print(f"Contratos coletados e salvos em: {caminho}")
