from datetime import datetime
from pathlib import Path
import sqlite3
import sys

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_FILE = BASE_DIR / "database" / "govinsight.db"
REPORTS_DIR = BASE_DIR / "reports"
INSIGHTS_FILE = REPORTS_DIR / "insights_contratos.md"

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from anomaly_detection.detectar_anomalias import detectar_anomalias_iqr


def carregar_contratos() -> pd.DataFrame:
    # O agente le a tabela de contratos ja atualizada pelo pipeline de automacao.
    with sqlite3.connect(DATABASE_FILE) as conexao:
        return pd.read_sql_query("SELECT * FROM contratos", conexao)


def formatar_moeda(valor: float) -> str:
    texto = f"R$ {valor:,.2f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def calcular_insights(dados: pd.DataFrame) -> dict:
    # Calcula os principais achados analiticos sem usar IA generativa.
    if dados.empty:
        return {
            "valor_total": 0,
            "total_contratos": 0,
            "total_fornecedores": 0,
            "ranking_fornecedores": pd.DataFrame(),
            "ranking_orgaos": pd.DataFrame(),
            "concentracao_top5": 0,
            "anomalias": pd.DataFrame(),
        }

    ranking_fornecedores = (
        dados.groupby("fornecedor", as_index=False)["valor_contrato"]
        .sum()
        .sort_values("valor_contrato", ascending=False)
    )
    ranking_orgaos = (
        dados.groupby("orgao", as_index=False)["valor_contrato"]
        .sum()
        .sort_values("valor_contrato", ascending=False)
    )
    valor_total = dados["valor_contrato"].sum()
    concentracao_top5 = ranking_fornecedores.head(5)["valor_contrato"].sum() / valor_total if valor_total else 0

    contratos_para_iqr = dados.rename(columns={"valor_contrato": "valor"})
    anomalias, _ = detectar_anomalias_iqr(contratos_para_iqr)

    return {
        "valor_total": valor_total,
        "total_contratos": len(dados),
        "total_fornecedores": dados["fornecedor"].nunique(),
        "ranking_fornecedores": ranking_fornecedores,
        "ranking_orgaos": ranking_orgaos,
        "concentracao_top5": concentracao_top5,
        "anomalias": anomalias,
    }


def gerar_markdown(insights: dict) -> str:
    # Transforma os achados em um documento simples para leitura humana.
    gerado_em = datetime.now().strftime("%d/%m/%Y %H:%M")
    ranking_fornecedores = insights["ranking_fornecedores"].head(10)
    ranking_orgaos = insights["ranking_orgaos"].head(10)
    anomalias = insights["anomalias"].head(10)

    linhas = [
        "# Insights de Contratos Publicos",
        "",
        f"Gerado em: {gerado_em}",
        "",
        "## Resumo",
        "",
        f"- Total de contratos analisados: {insights['total_contratos']}",
        f"- Total de fornecedores identificados: {insights['total_fornecedores']}",
        f"- Valor total contratado: {formatar_moeda(insights['valor_total'])}",
        f"- Concentracao dos 5 maiores fornecedores: {insights['concentracao_top5']:.1%}",
        f"- Contratos fora do padrao pelo IQR: {len(insights['anomalias'])}",
        "",
        "## Top Fornecedores",
        "",
    ]

    for _, linha in ranking_fornecedores.iterrows():
        linhas.append(f"- {linha['fornecedor']}: {formatar_moeda(linha['valor_contrato'])}")

    linhas.extend(["", "## Top Orgaos", ""])

    for _, linha in ranking_orgaos.iterrows():
        linhas.append(f"- {linha['orgao']}: {formatar_moeda(linha['valor_contrato'])}")

    linhas.extend(["", "## Pontos de Atencao", ""])

    if insights["concentracao_top5"] >= 0.5:
        linhas.append(
            "- Alta concentracao: os 5 maiores fornecedores representam "
            f"{insights['concentracao_top5']:.1%} do valor contratado."
        )
    else:
        linhas.append("- A concentracao dos 5 maiores fornecedores nao ultrapassou 50%.")

    if anomalias.empty:
        linhas.append("- Nenhum contrato fora do padrao foi identificado pelo metodo IQR.")
    else:
        linhas.append("- Foram encontrados contratos fora do padrao. Maiores casos:")
        for _, linha in anomalias.iterrows():
            linhas.append(
                f"  - {linha['fornecedor']} | {linha['orgao']} | "
                f"{formatar_moeda(linha['valor'])}"
            )

    linhas.extend(
        [
            "",
            "## Observacao",
            "",
            "Estes insights indicam pontos para investigacao analitica. "
            "Eles nao representam conclusao de irregularidade.",
        ]
    )

    return "\n".join(linhas)


def executar_agente(caminho_saida: Path = INSIGHTS_FILE) -> Path:
    # Executa o ciclo completo do agente: ler dados, analisar e gerar arquivo.
    dados = carregar_contratos()
    insights = calcular_insights(dados)
    markdown = gerar_markdown(insights)

    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    caminho_saida.write_text(markdown, encoding="utf-8")
    return caminho_saida


if __name__ == "__main__":
    caminho = executar_agente()
    print(f"Insights gerados em: {caminho}")
