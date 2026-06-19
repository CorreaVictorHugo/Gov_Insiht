from pathlib import Path
import sqlite3
import sys

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_RAW_FILE = BASE_DIR / "data" / "raw" / "contratos_oficiais" / "contratos.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "contratos_oficiais_tratados.csv"
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


MAPEAMENTO_COLUNAS = {
    "orgao": [
        "orgao",
        "órgão",
        "nome orgao",
        "nome órgão",
        "orgao contratante",
        "órgão contratante",
        "nome orgao superior",
        "nome órgão superior",
        "unidade gestora",
        "nome unidade gestora",
    ],
    "fornecedor": [
        "fornecedor",
        "nome fornecedor",
        "contratado",
        "nome contratado",
        "razao social",
        "razão social",
        "nome razao social",
        "nome razão social",
    ],
    "cnpj": [
        "cnpj",
        "cnpj fornecedor",
        "cnpj contratado",
        "cpf cnpj fornecedor",
        "cpf/cnpj fornecedor",
        "cpf cnpj contratado",
        "cpf/cnpj contratado",
    ],
    "modalidade": [
        "modalidade",
        "modalidade compra",
        "modalidade contratacao",
        "modalidade contratação",
        "tipo contrato",
        "tipo de contrato",
    ],
    "objeto": [
        "objeto",
        "descricao objeto",
        "descrição objeto",
        "objeto contrato",
        "objeto do contrato",
    ],
    "uf": [
        "uf",
        "estado",
        "sigla uf",
    ],
    "valor_contrato": [
        "valor contrato",
        "valor do contrato",
        "valor global",
        "valor inicial",
        "valor inicial compra",
        "valor contratado",
        "valor",
    ],
    "situacao": [
        "situacao",
        "situação",
        "status",
        "situacao contrato",
        "situação contrato",
    ],
    "data": [
        "data assinatura",
        "data de assinatura",
        "data inicio vigencia",
        "data início vigência",
        "data publicacao",
        "data publicação",
        "data",
    ],
}


def normalizar_coluna(coluna: str) -> str:
    # Simplifica o nome da coluna para comparar layouts diferentes.
    return " ".join(str(coluna).lower().replace("_", " ").replace("-", " ").split())


def carregar_csv(caminho: Path) -> pd.DataFrame:
    # Tenta ler CSV oficial com combinacoes comuns de separador e encoding.
    tentativas = [
        {"sep": ";", "encoding": "latin1"},
        {"sep": ";", "encoding": "utf-8"},
        {"sep": ",", "encoding": "utf-8"},
        {"sep": ",", "encoding": "latin1"},
    ]

    ultimo_erro = None
    for parametros in tentativas:
        try:
            return pd.read_csv(caminho, **parametros)
        except Exception as erro:
            ultimo_erro = erro

    raise ValueError(f"Nao foi possivel ler o CSV oficial de contratos: {ultimo_erro}")


def encontrar_coluna(df: pd.DataFrame, campo: str) -> str | None:
    # Procura uma coluna real que corresponda ao campo padrao do projeto.
    colunas_normalizadas = {normalizar_coluna(coluna): coluna for coluna in df.columns}

    for candidato in MAPEAMENTO_COLUNAS[campo]:
        coluna = colunas_normalizadas.get(normalizar_coluna(candidato))
        if coluna:
            return coluna

    return None


def converter_valor_brasileiro(serie: pd.Series) -> pd.Series:
    # Converte valores como "1.234,56" ou "1234.56" para numero.
    texto = serie.astype(str).str.strip()
    texto = texto.str.replace("R$", "", regex=False).str.replace(" ", "", regex=False)

    contem_virgula = texto.str.contains(",", regex=False, na=False)
    texto = texto.where(
        ~contem_virgula,
        texto.str.replace(".", "", regex=False).str.replace(",", ".", regex=False),
    )

    return pd.to_numeric(texto, errors="coerce")


def transformar_contratos_oficiais(df: pd.DataFrame) -> pd.DataFrame:
    # Mapeia colunas oficiais para o modelo padrao de contratos do GovInsight AI.
    colunas_mapeadas = {
        campo: encontrar_coluna(df, campo)
        for campo in MAPEAMENTO_COLUNAS
    }

    obrigatorios = ["orgao", "fornecedor", "valor_contrato"]
    ausentes = [campo for campo in obrigatorios if not colunas_mapeadas[campo]]
    if ausentes:
        colunas_disponiveis = ", ".join(map(str, df.columns))
        raise ValueError(
            "Nao foi possivel mapear colunas obrigatorias "
            f"{ausentes}. Colunas encontradas: {colunas_disponiveis}"
        )

    dados = pd.DataFrame()
    dados["orgao"] = df[colunas_mapeadas["orgao"]].astype(str).str.strip()
    dados["fornecedor"] = df[colunas_mapeadas["fornecedor"]].astype(str).str.strip()
    dados["valor_contrato"] = converter_valor_brasileiro(df[colunas_mapeadas["valor_contrato"]])

    dados["cnpj"] = (
        df[colunas_mapeadas["cnpj"]].astype(str).str.strip()
        if colunas_mapeadas["cnpj"]
        else "Nao informado"
    )
    dados["modalidade"] = (
        df[colunas_mapeadas["modalidade"]].astype(str).str.strip()
        if colunas_mapeadas["modalidade"]
        else "Nao informado"
    )
    dados["objeto"] = (
        df[colunas_mapeadas["objeto"]].astype(str).str.strip()
        if colunas_mapeadas["objeto"]
        else "Nao informado"
    )
    dados["uf"] = (
        df[colunas_mapeadas["uf"]].fillna("Nacional").astype(str).str.strip()
        if colunas_mapeadas["uf"]
        else "Nacional"
    )
    dados["situacao"] = (
        df[colunas_mapeadas["situacao"]].astype(str).str.strip()
        if colunas_mapeadas["situacao"]
        else "Nao informado"
    )

    if colunas_mapeadas["data"]:
        datas = pd.to_datetime(df[colunas_mapeadas["data"]], errors="coerce", dayfirst=True)
    else:
        datas = pd.Series(pd.NaT, index=df.index)

    dados["ano"] = datas.dt.year.astype("Int64")
    dados["mes"] = datas.dt.month.astype("Int64")
    dados["periodo"] = pd.to_datetime(
        dados["ano"].astype(str) + "-" + dados["mes"].astype(str) + "-01",
        errors="coerce",
    )

    dados = dados.dropna(subset=["valor_contrato"])
    dados = dados[dados["valor_contrato"] >= 0]
    dados["tipo_base"] = "oficial"
    dados["fonte_dados"] = "Base oficial de contratos publicos"

    return dados.sort_values("valor_contrato", ascending=False).reset_index(drop=True)


def salvar_csv_tratado(df: pd.DataFrame, caminho: Path = PROCESSED_FILE) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho, index=False)


def carregar_sqlite(df: pd.DataFrame, caminho: Path = DATABASE_FILE) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho) as conexao:
        df.to_sql("contratos", conexao, if_exists="replace", index=False)


def executar_pipeline(caminho_csv: Path = DEFAULT_RAW_FILE) -> pd.DataFrame:
    dados_brutos = carregar_csv(caminho_csv)
    dados_tratados = transformar_contratos_oficiais(dados_brutos)
    salvar_csv_tratado(dados_tratados)
    carregar_sqlite(dados_tratados)
    return dados_tratados


if __name__ == "__main__":
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_RAW_FILE
    resultado = executar_pipeline(caminho)
    print(f"Pipeline oficial de contratos concluido. Linhas processadas: {len(resultado)}")
    print(f"CSV tratado: {PROCESSED_FILE}")
    print(f"Banco SQLite: {DATABASE_FILE}")
