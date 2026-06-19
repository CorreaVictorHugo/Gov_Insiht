from pathlib import Path
import sqlite3

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "despesas_oficiais" / "202601_Despesas.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "despesas_oficiais_tratadas.csv"
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def carregar_csv_oficial(caminho: Path = RAW_FILE) -> pd.DataFrame:
    # O arquivo do Portal da Transparencia usa separador ; e acentos em latin1.
    return pd.read_csv(caminho, sep=";", encoding="latin1")


def converter_valor_brasileiro(serie: pd.Series) -> pd.Series:
    # Converte numeros no formato brasileiro, como "1.234,56", para float.
    return pd.to_numeric(
        serie.astype(str).str.replace(".", "", regex=False).str.replace(",", ".", regex=False),
        errors="coerce",
    )


def transformar_despesas_oficiais(df: pd.DataFrame) -> pd.DataFrame:
    # Mapeia as colunas reais do Portal para o modelo usado pelo dashboard.
    dados = pd.DataFrame()
    periodo_texto = df["Ano e mês do lançamento"].astype(str)

    dados["ano"] = pd.to_numeric(periodo_texto.str.slice(0, 4), errors="coerce").astype("Int64")
    dados["mes"] = pd.to_numeric(periodo_texto.str.slice(5, 7), errors="coerce").astype("Int64")
    dados["orgao"] = df["Nome Órgão Superior"].astype(str).str.strip()
    dados["categoria"] = df["Nome Categoria Econômica"].astype(str).str.strip()
    dados["grupo_despesa"] = df["Nome Grupo de Despesa"].astype(str).str.strip()
    dados["elemento_despesa"] = df["Nome Elemento de Despesa"].astype(str).str.strip()
    dados["funcao"] = df["Nome Função"].astype(str).str.strip()
    dados["subfuncao"] = df["Nome Subfunção"].astype(str).str.strip()
    dados["programa"] = df["Nome Programa Orçamentário"].astype(str).str.strip()
    dados["acao"] = df["Nome Ação"].astype(str).str.strip()
    dados["uf"] = df["UF"].fillna("Nacional").astype(str).str.strip()

    # Esta base nao tem fornecedor/favorecido. Usamos unidade gestora como entidade executora.
    dados["favorecido"] = df["Nome Unidade Gestora"].astype(str).str.strip()
    dados["valor_empenhado"] = converter_valor_brasileiro(df["Valor Empenhado (R$)"])
    dados["valor_liquidado"] = converter_valor_brasileiro(df["Valor Liquidado (R$)"])
    dados["valor_pago"] = converter_valor_brasileiro(df["Valor Pago (R$)"])

    # O dashboard usa a coluna generica "valor". Para execucao de despesas, usamos valor pago.
    dados["valor"] = dados["valor_pago"]
    dados["trimestre"] = ((dados["mes"] - 1) // 3) + 1
    dados["periodo"] = pd.to_datetime(
        dados["ano"].astype(str) + "-" + dados["mes"].astype(str) + "-01",
        errors="coerce",
    )
    dados["tipo_base"] = "oficial"
    dados["fonte_dados"] = "Portal da Transparencia - Execucao de Despesas 2026/01"

    # Mantemos valores negativos porque bases oficiais podem trazer estornos ou ajustes.
    # Remover esses registros deixaria o total maior que a soma liquida do CSV original.
    dados = dados.dropna(subset=["ano", "mes", "periodo", "valor"])

    return dados.sort_values(["periodo", "orgao", "valor"], ascending=[True, True, False]).reset_index(drop=True)


def salvar_csv_tratado(df: pd.DataFrame, caminho: Path = PROCESSED_FILE) -> None:
    # Mantem uma copia tratada da base oficial para auditoria e estudo.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho, index=False)


def carregar_sqlite(df: pd.DataFrame, caminho: Path = DATABASE_FILE) -> None:
    # Substitui a tabela despesas pela versao oficial tratada.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho) as conexao:
        df.to_sql("despesas", conexao, if_exists="replace", index=False)


def executar_pipeline() -> pd.DataFrame:
    # Fluxo oficial: ler CSV baixado, padronizar colunas, salvar CSV e atualizar SQLite.
    dados_brutos = carregar_csv_oficial()
    dados_tratados = transformar_despesas_oficiais(dados_brutos)
    salvar_csv_tratado(dados_tratados)
    carregar_sqlite(dados_tratados)
    return dados_tratados


if __name__ == "__main__":
    resultado = executar_pipeline()
    print(f"Pipeline oficial concluido. Linhas processadas: {len(resultado)}")
    print(f"CSV tratado: {PROCESSED_FILE}")
    print(f"Banco SQLite: {DATABASE_FILE}")
