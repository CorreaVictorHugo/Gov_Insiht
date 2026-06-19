from pathlib import Path
import json
import sqlite3
import sys

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw" / "api"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "contratos_api_tratados.csv"
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"


def obter_valor(dados: dict, caminho: list[str], padrao=None):
    # A resposta da API tem objetos aninhados. Esta funcao acessa esses campos com seguranca.
    atual = dados
    for chave in caminho:
        if not isinstance(atual, dict):
            return padrao
        atual = atual.get(chave)
        if atual is None:
            return padrao
    return atual


def carregar_json(caminho: Path) -> list[dict]:
    return json.loads(caminho.read_text(encoding="utf-8"))


def transformar_contratos_api(registros: list[dict]) -> pd.DataFrame:
    # Converte a estrutura JSON oficial para o modelo de contratos usado no dashboard.
    colunas = [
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
        "numero",
        "numero_processo",
        "data_assinatura",
        "data_inicio_vigencia",
        "data_fim_vigencia",
        "tipo_base",
        "fonte_dados",
        "data_base",
        "periodo",
    ]

    if not registros:
        return pd.DataFrame(columns=colunas)

    linhas = []

    for item in registros:
        data_base = item.get("dataAssinatura") or item.get("dataInicioVigencia")
        valor_contrato = item.get("valorFinalCompra") or item.get("valorInicialCompra")

        linhas.append(
            {
                "ano": None,
                "mes": None,
                "orgao": obter_valor(item, ["unidadeGestora", "orgaoVinculado", "nome"], "Nao informado"),
                "fornecedor": obter_valor(item, ["fornecedor", "nome"], "Nao informado"),
                "cnpj": obter_valor(item, ["fornecedor", "cpfCnpj"], "Nao informado"),
                "modalidade": item.get("modalidadeCompra") or "Nao informado",
                "objeto": item.get("objeto") or "Nao informado",
                "uf": obter_valor(item, ["unidadeGestora", "municipio", "uf", "sigla"], "Nacional"),
                "valor_contrato": valor_contrato,
                "situacao": item.get("situacaoContrato") or "Nao informado",
                "numero": item.get("numero"),
                "numero_processo": item.get("numeroProcesso"),
                "data_assinatura": item.get("dataAssinatura"),
                "data_inicio_vigencia": item.get("dataInicioVigencia"),
                "data_fim_vigencia": item.get("dataFimVigencia"),
                "tipo_base": "oficial_api",
                "fonte_dados": "API Portal da Transparencia - Contratos",
                "data_base": data_base,
            }
        )

    dados = pd.DataFrame(linhas)
    if dados.empty:
        return dados

    datas = pd.to_datetime(dados["data_base"], errors="coerce")
    dados["ano"] = datas.dt.year.astype("Int64")
    dados["mes"] = datas.dt.month.astype("Int64")
    dados["periodo"] = pd.to_datetime(
        dados["ano"].astype(str) + "-" + dados["mes"].astype(str) + "-01",
        errors="coerce",
    )
    dados["valor_contrato"] = pd.to_numeric(dados["valor_contrato"], errors="coerce")
    dados = dados.dropna(subset=["valor_contrato"])
    dados = dados[dados["valor_contrato"] >= 0]

    return dados.sort_values("valor_contrato", ascending=False).reset_index(drop=True)


def salvar_csv_tratado(df: pd.DataFrame, caminho: Path = PROCESSED_FILE) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho, index=False)


def carregar_sqlite(df: pd.DataFrame, caminho: Path = DATABASE_FILE) -> None:
    if df.empty:
        print("Nenhum contrato retornado pela API. A tabela contratos nao foi atualizada.")
        return

    caminho.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho) as conexao:
        df.to_sql("contratos", conexao, if_exists="replace", index=False)


def executar_pipeline(caminho_json: Path) -> pd.DataFrame:
    registros = carregar_json(caminho_json)
    dados_tratados = transformar_contratos_api(registros)
    salvar_csv_tratado(dados_tratados)
    carregar_sqlite(dados_tratados)
    return dados_tratados


if __name__ == "__main__":
    if len(sys.argv) > 1:
        caminho = Path(sys.argv[1])
    else:
        arquivos = sorted(RAW_DIR.glob("contratos_*.json"), key=lambda item: item.stat().st_mtime)
        if not arquivos:
            raise FileNotFoundError("Nenhum JSON de contratos encontrado em data/raw/api.")
        caminho = arquivos[-1]

    resultado = executar_pipeline(caminho)
    print(f"Pipeline de contratos da API concluido. Linhas processadas: {len(resultado)}")
    print(f"Arquivo bruto: {caminho}")
    print(f"CSV tratado: {PROCESSED_FILE}")
    print(f"Banco SQLite: {DATABASE_FILE}")
