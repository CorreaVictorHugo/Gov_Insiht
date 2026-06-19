from pathlib import Path
import argparse
import sys


BASE_DIR = Path(__file__).resolve().parents[1]

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from automation.coletar_contratos_multiplos_orgaos import ORGAOS_PADRAO, coletar_multiplos_orgaos
from etl.processar_contratos_api import executar_pipeline


def atualizar_contratos(
    codigos_orgaos: list[str],
    data_inicial: str,
    data_final: str,
    max_paginas: int,
) -> int:
    # Executa coleta e ETL em sequencia para atualizar a tabela contratos.
    caminho_json = coletar_multiplos_orgaos(
        codigos_orgaos=codigos_orgaos,
        data_inicial=data_inicial,
        data_final=data_final,
        max_paginas=max_paginas,
    )
    dados = executar_pipeline(Path(caminho_json))
    return len(dados)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Atualiza contratos via API e ETL.")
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

    total = atualizar_contratos(
        codigos_orgaos=args.orgaos,
        data_inicial=args.data_inicial,
        data_final=args.data_final,
        max_paginas=args.max_paginas,
    )
    print(f"Tabela contratos atualizada com {total} registros.")
