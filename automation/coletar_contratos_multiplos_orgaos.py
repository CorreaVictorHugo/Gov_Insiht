from pathlib import Path
import argparse
import json
import sys


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw" / "api"

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from automation.coletar_contratos_api import coletar_contratos


ORGAOS_PADRAO = {
    "26000": "Ministerio da Educacao",
    "36000": "Ministerio da Saude",
    "39000": "Ministerio dos Transportes",
    "52000": "Ministerio da Defesa",
    "25000": "Ministerio da Fazenda",
}


def coletar_multiplos_orgaos(
    codigos_orgaos: list[str],
    data_inicial: str,
    data_final: str,
    max_paginas: int,
) -> Path:
    # Coleta contratos de varios orgaos e consolida tudo em um unico JSON bruto.
    registros_consolidados = []

    for codigo in codigos_orgaos:
        caminho_orgao = coletar_contratos(
            codigo_orgao=codigo,
            data_inicial=data_inicial,
            data_final=data_final,
            max_paginas=max_paginas,
        )
        registros = json.loads(caminho_orgao.read_text(encoding="utf-8"))
        for registro in registros:
            registro["_codigoOrgaoConsulta"] = codigo
            registro["_nomeOrgaoConsulta"] = ORGAOS_PADRAO.get(codigo, "Orgao nao mapeado")
        registros_consolidados.extend(registros)
        print(f"Orgao {codigo}: {len(registros)} contratos")

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    nome_arquivo = (
        "contratos_multiplos_orgaos_"
        f"{data_inicial.replace('/', '-')}_"
        f"{data_final.replace('/', '-')}.json"
    )
    caminho_saida = RAW_DIR / nome_arquivo
    caminho_saida.write_text(
        json.dumps(registros_consolidados, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Total consolidado: {len(registros_consolidados)} contratos")
    return caminho_saida


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Coleta contratos de multiplos orgaos pela API.")
    parser.add_argument(
        "--orgaos",
        nargs="+",
        default=list(ORGAOS_PADRAO.keys()),
        help="Lista de codigos SIAFI dos orgaos.",
    )
    parser.add_argument("--data-inicial", default="01/01/2025", help="Data inicial DD/MM/AAAA.")
    parser.add_argument("--data-final", default="31/12/2025", help="Data final DD/MM/AAAA.")
    parser.add_argument("--max-paginas", type=int, default=2, help="Maximo de paginas por orgao.")
    args = parser.parse_args()

    caminho = coletar_multiplos_orgaos(
        codigos_orgaos=args.orgaos,
        data_inicial=args.data_inicial,
        data_final=args.data_final,
        max_paginas=args.max_paginas,
    )
    print(f"Arquivo consolidado salvo em: {caminho}")
