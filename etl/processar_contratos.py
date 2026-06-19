from pathlib import Path
import sqlite3

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "amostra_contratos_publicos.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "contratos_tratados.csv"
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def carregar_contratos_brutos(caminho: Path = RAW_FILE) -> pd.DataFrame:
    # Le a base bruta de contratos. Nesta etapa, a base ainda e didatica.
    return pd.read_csv(caminho, sep=";")


def transformar_contratos(df: pd.DataFrame) -> pd.DataFrame:
    # Padroniza as colunas que o dashboard de contratos precisa.
    colunas_obrigatorias = {
        "ano",
        "mes",
        "orgao",
        "fornecedor",
        "cnpj",
        "modalidade",
        "objeto",
        "uf",
        "valor_contrato",
        "situacao",
    }
    colunas_ausentes = colunas_obrigatorias - set(df.columns)

    if colunas_ausentes:
        raise ValueError(f"Colunas ausentes no arquivo de contratos: {sorted(colunas_ausentes)}")

    dados = df.copy()
    dados["ano"] = pd.to_numeric(dados["ano"], errors="coerce").astype("Int64")
    dados["mes"] = pd.to_numeric(dados["mes"], errors="coerce").astype("Int64")
    dados["valor_contrato"] = pd.to_numeric(dados["valor_contrato"], errors="coerce")

    campos_texto = ["orgao", "fornecedor", "cnpj", "modalidade", "objeto", "uf", "situacao"]
    for campo in campos_texto:
        dados[campo] = dados[campo].astype(str).str.strip()

    dados = dados.dropna(subset=["ano", "mes", "valor_contrato"])
    dados = dados[dados["valor_contrato"] >= 0]
    dados["periodo"] = pd.to_datetime(
        dados["ano"].astype(str) + "-" + dados["mes"].astype(str) + "-01",
        errors="coerce",
    )
    dados = dados.dropna(subset=["periodo"])
    dados["tipo_base"] = "ficticia"
    dados["fonte_dados"] = "Amostra didatica de contratos publicos"

    return dados.sort_values(["periodo", "orgao", "valor_contrato"], ascending=[True, True, False]).reset_index(drop=True)


def salvar_csv_tratado(df: pd.DataFrame, caminho: Path = PROCESSED_FILE) -> None:
    # Salva uma copia tratada para estudo e conferencia.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho, index=False)


def carregar_sqlite(df: pd.DataFrame, caminho: Path = DATABASE_FILE) -> None:
    # Cria ou substitui a tabela de contratos sem apagar a tabela de despesas.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho) as conexao:
        df.to_sql("contratos", conexao, if_exists="replace", index=False)


def executar_pipeline() -> pd.DataFrame:
    # Fluxo completo de contratos: extrair, transformar e carregar.
    dados_brutos = carregar_contratos_brutos()
    dados_tratados = transformar_contratos(dados_brutos)
    salvar_csv_tratado(dados_tratados)
    carregar_sqlite(dados_tratados)
    return dados_tratados


if __name__ == "__main__":
    resultado = executar_pipeline()
    print(f"Pipeline de contratos concluido. Linhas processadas: {len(resultado)}")
    print(f"CSV tratado: {PROCESSED_FILE}")
    print(f"Banco SQLite: {DATABASE_FILE}")
