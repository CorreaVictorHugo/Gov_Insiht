from pathlib import Path
import sqlite3

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def carregar_despesas() -> pd.DataFrame:
    # Se o banco ainda nao existe, o app recebe um DataFrame vazio e mostra aviso.
    if not DATABASE_FILE.exists():
        return pd.DataFrame()

    # Le a tabela criada pelo ETL dentro do arquivo SQLite.
    with sqlite3.connect(DATABASE_FILE) as conexao:
        dados = pd.read_sql_query("SELECT * FROM despesas", conexao)

    # Converte a coluna de periodo para data, permitindo graficos temporais.
    if "periodo" in dados.columns:
        dados["periodo"] = pd.to_datetime(dados["periodo"], errors="coerce")

    return dados


def calcular_kpis(dados: pd.DataFrame) -> dict:
    # Retorna valores zerados para o dashboard nao quebrar quando nao houver dados.
    if dados.empty:
        return {
            "valor_total": 0,
            "total_registros": 0,
            "total_orgaos": 0,
            "ticket_medio": 0,
            "maior_despesa": 0,
            "menor_despesa": 0,
            "orgao_maior_gasto": "Sem dados",
            "valor_orgao_maior_gasto": 0,
            "categoria_maior_gasto": "Sem dados",
            "valor_categoria_maior_gasto": 0,
        }

    orgaos = dados.groupby("orgao")["valor"].sum().sort_values(ascending=False)
    categorias = dados.groupby("categoria")["valor"].sum().sort_values(ascending=False)

    # KPIs principais exibidos no topo do dashboard.
    return {
        "valor_total": dados["valor"].sum(),
        "total_registros": len(dados),
        "total_orgaos": dados["orgao"].nunique(),
        "ticket_medio": dados["valor"].mean(),
        "maior_despesa": dados["valor"].max(),
        "menor_despesa": dados["valor"].min(),
        "orgao_maior_gasto": orgaos.index[0],
        "valor_orgao_maior_gasto": orgaos.iloc[0],
        "categoria_maior_gasto": categorias.index[0],
        "valor_categoria_maior_gasto": categorias.iloc[0],
    }
