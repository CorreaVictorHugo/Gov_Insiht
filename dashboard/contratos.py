from pathlib import Path
import sqlite3

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def carregar_contratos() -> pd.DataFrame:
    # Le a tabela de contratos quando ela ja foi criada pelo ETL.
    if not DATABASE_FILE.exists():
        return pd.DataFrame()

    with sqlite3.connect(DATABASE_FILE) as conexao:
        tabelas = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='contratos'",
            conexao,
        )
        if tabelas.empty:
            return pd.DataFrame()

        dados = pd.read_sql_query("SELECT * FROM contratos", conexao)

    if "periodo" in dados.columns:
        dados["periodo"] = pd.to_datetime(dados["periodo"], errors="coerce")

    return dados


def calcular_kpis_contratos(dados: pd.DataFrame) -> dict:
    # KPIs para avaliar fornecedores, valores contratados e concentracao.
    if dados.empty:
        return {
            "total_contratos": 0,
            "valor_total": 0,
            "fornecedores": 0,
            "orgao_maior_contratacao": "Sem dados",
            "valor_orgao_maior_contratacao": 0,
            "fornecedor_lider": "Sem dados",
            "valor_fornecedor_lider": 0,
            "concentracao_top5": 0,
        }

    por_orgao = dados.groupby("orgao")["valor_contrato"].sum().sort_values(ascending=False)
    por_fornecedor = dados.groupby("fornecedor")["valor_contrato"].sum().sort_values(ascending=False)
    valor_total = dados["valor_contrato"].sum()
    concentracao_top5 = por_fornecedor.head(5).sum() / valor_total if valor_total else 0

    return {
        "total_contratos": len(dados),
        "valor_total": valor_total,
        "fornecedores": dados["fornecedor"].nunique(),
        "orgao_maior_contratacao": por_orgao.index[0],
        "valor_orgao_maior_contratacao": por_orgao.iloc[0],
        "fornecedor_lider": por_fornecedor.index[0],
        "valor_fornecedor_lider": por_fornecedor.iloc[0],
        "concentracao_top5": concentracao_top5,
    }
