from pathlib import Path
import sqlite3

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "amostra_despesas_publicas.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "despesas_tratadas.csv"
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def carregar_dados_brutos(caminho: Path = RAW_FILE) -> pd.DataFrame:
    # Le o arquivo original exatamente como ele chegou na pasta data/raw.
    return pd.read_csv(caminho, sep=";")


def transformar_despesas(df: pd.DataFrame) -> pd.DataFrame:
    # Garante que o CSV tenha as colunas minimas que o pipeline precisa.
    colunas_obrigatorias = {
        "ano",
        "mes",
        "orgao",
        "categoria",
        "favorecido",
        "uf",
        "valor",
    }
    colunas_ausentes = colunas_obrigatorias - set(df.columns)

    if colunas_ausentes:
        raise ValueError(f"Colunas ausentes no arquivo bruto: {sorted(colunas_ausentes)}")

    dados = df.copy()

    # Converte colunas numericas. Valores invalidos viram nulos e serao tratados depois.
    dados["ano"] = pd.to_numeric(dados["ano"], errors="coerce").astype("Int64")
    dados["mes"] = pd.to_numeric(dados["mes"], errors="coerce").astype("Int64")
    dados["valor"] = pd.to_numeric(dados["valor"], errors="coerce")

    # Calcula o trimestre a partir do mes: jan-mar = 1, abr-jun = 2, etc.
    dados["trimestre"] = ((dados["mes"] - 1) // 3) + 1

    # Remove espacos extras em campos de texto para evitar duplicidades falsas.
    campos_texto = ["orgao", "categoria", "favorecido", "uf"]
    for campo in campos_texto:
        dados[campo] = dados[campo].astype(str).str.strip()

    # Remove registros sem informacoes essenciais e valores negativos.
    dados = dados.dropna(subset=["ano", "mes", "valor"])
    dados = dados[dados["valor"] >= 0]

    # Cria uma data padrao para permitir graficos por periodo no dashboard.
    dados["periodo"] = pd.to_datetime(
        dados["ano"].astype(str) + "-" + dados["mes"].astype(str) + "-01",
        errors="coerce",
    )
    dados = dados.dropna(subset=["periodo"])
    dados["tipo_base"] = "ficticia"
    dados["fonte_dados"] = "Amostra didatica criada para desenvolvimento"

    # Ordena o resultado final para facilitar leitura e comparacao.
    return dados.sort_values(["periodo", "orgao", "valor"]).reset_index(drop=True)


def salvar_csv_tratado(df: pd.DataFrame, caminho: Path = PROCESSED_FILE) -> None:
    # Salva uma copia tratada para conferencia humana ou uso em outras ferramentas.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho, index=False)


def carregar_sqlite(df: pd.DataFrame, caminho: Path = DATABASE_FILE) -> None:
    # Grava os dados no SQLite, que sera a base consultada pelo dashboard.
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho) as conexao:
        df.to_sql("despesas", conexao, if_exists="replace", index=False)


def executar_pipeline() -> pd.DataFrame:
    # Orquestra o fluxo completo: extrair, transformar e carregar.
    dados_brutos = carregar_dados_brutos()
    dados_tratados = transformar_despesas(dados_brutos)
    salvar_csv_tratado(dados_tratados)
    carregar_sqlite(dados_tratados)
    return dados_tratados


if __name__ == "__main__":
    resultado = executar_pipeline()
    print(f"Pipeline concluido. Linhas processadas: {len(resultado)}")
    print(f"CSV tratado: {PROCESSED_FILE}")
    print(f"Banco SQLite: {DATABASE_FILE}")
