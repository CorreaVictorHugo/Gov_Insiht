from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
ARQUIVOS_TECNICOS = {".gitkeep", "__pycache__"}


def obter_info_arquivo(caminho: Path) -> dict:
    # Coleta metadados simples para mostrar no app sem abrir o arquivo inteiro.
    if not caminho.exists():
        return {
            "arquivo": caminho.name,
            "caminho": str(caminho.relative_to(BASE_DIR)),
            "existe": "Nao",
            "tamanho_kb": 0,
            "modificado_em": "",
        }

    return {
        "arquivo": caminho.name,
        "caminho": str(caminho.relative_to(BASE_DIR)),
        "existe": "Sim",
        "tamanho_kb": round(caminho.stat().st_size / 1024, 2),
        "modificado_em": pd.to_datetime(caminho.stat().st_mtime, unit="s").strftime("%d/%m/%Y %H:%M"),
    }


def listar_fontes_projeto() -> pd.DataFrame:
    # Lista os principais arquivos que alimentam ou documentam a aplicacao.
    caminhos = [
        BASE_DIR / "data" / "raw" / "despesas_oficiais" / "202601_Despesas.csv",
        BASE_DIR / "data" / "processed" / "despesas_oficiais_tratadas.csv",
        BASE_DIR / "data" / "raw" / "api" / "contratos_multiplos_orgaos_01-01-2025_31-12-2025.json",
        BASE_DIR / "data" / "processed" / "contratos_api_tratados.csv",
        BASE_DIR / "database" / "govinsight.db",
        BASE_DIR / "reports" / "relatorio_govinsight.pdf",
        BASE_DIR / "reports" / "insights_contratos.md",
    ]

    documentos = [
        caminho
        for caminho in sorted((BASE_DIR / "data" / "documents").glob("*"))
        if caminho.name not in ARQUIVOS_TECNICOS and not caminho.name.endswith(".pyc")
    ]
    caminhos.extend(documentos)

    return pd.DataFrame([obter_info_arquivo(caminho) for caminho in caminhos])
