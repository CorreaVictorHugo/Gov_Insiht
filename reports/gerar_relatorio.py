from datetime import datetime
from pathlib import Path
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

BASE_DIR = Path(__file__).resolve().parents[1]
REPORTS_DIR = BASE_DIR / "reports"

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from anomaly_detection.detectar_anomalias import detectar_anomalias_iqr
from dashboard.dados import calcular_kpis, carregar_despesas


def formatar_moeda(valor: float) -> str:
    # Mantem o formato simples para evitar dependencia de configuracao regional.
    return f"R$ {valor:,.2f}"


def criar_tabela(titulo: str, cabecalho: list[str], linhas: list[list[str]]) -> list:
    # Cria um bloco com titulo e tabela para reaproveitar no PDF.
    estilos = getSampleStyleSheet()
    elementos = [Paragraph(titulo, estilos["Heading2"])]

    tabela = Table([cabecalho] + linhas, repeatRows=1)
    tabela.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f4f6")]),
            ]
        )
    )

    elementos.extend([tabela, Spacer(1, 0.4 * cm)])
    return elementos


def gerar_relatorio_pdf(caminho_saida: Path | None = None) -> Path:
    # Gera um relatorio executivo simples com os dados que ja alimentam o dashboard.
    dados = carregar_despesas()
    if dados.empty:
        raise ValueError("Nao ha dados carregados para gerar relatorio.")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    if caminho_saida is None:
        caminho_saida = REPORTS_DIR / "relatorio_govinsight.pdf"

    kpis = calcular_kpis(dados)
    anomalias, resumo_anomalias = detectar_anomalias_iqr(dados)
    estilos = getSampleStyleSheet()

    documento = SimpleDocTemplate(
        str(caminho_saida),
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    fonte = dados["fonte_dados"].iloc[0] if "fonte_dados" in dados.columns else "Fonte nao informada"
    gerado_em = datetime.now().strftime("%d/%m/%Y %H:%M")

    elementos = [
        Paragraph("GovInsight AI - Relatorio Executivo", estilos["Title"]),
        Paragraph(f"Fonte dos dados: {fonte}", estilos["Normal"]),
        Paragraph(f"Gerado em: {gerado_em}", estilos["Normal"]),
        Spacer(1, 0.5 * cm),
        Paragraph("Resumo Executivo", estilos["Heading2"]),
        Paragraph(
            "Este relatorio apresenta uma visao inicial da execucao de despesas, "
            "incluindo indicadores gerais, rankings e pontos fora do padrao pelo metodo IQR.",
            estilos["Normal"],
        ),
        Spacer(1, 0.4 * cm),
    ]

    linhas_kpis = [
        ["Valor total", formatar_moeda(kpis["valor_total"])],
        ["Registros analisados", str(kpis["total_registros"])],
        ["Orgaos analisados", str(kpis["total_orgaos"])],
        ["Valor medio", formatar_moeda(kpis["ticket_medio"])],
        ["Maior despesa", formatar_moeda(kpis["maior_despesa"])],
        ["Menor despesa", formatar_moeda(kpis["menor_despesa"])],
    ]
    elementos.extend(criar_tabela("Indicadores Gerais", ["Indicador", "Valor"], linhas_kpis))

    ranking_orgaos = (
        dados.groupby("orgao", as_index=False)["valor"]
        .sum()
        .sort_values("valor", ascending=False)
        .head(10)
    )
    linhas_orgaos = [
        [linha["orgao"], formatar_moeda(linha["valor"])]
        for _, linha in ranking_orgaos.iterrows()
    ]
    elementos.extend(criar_tabela("Top 10 Orgaos por Valor", ["Orgao", "Valor"], linhas_orgaos))

    ranking_categorias = (
        dados.groupby("categoria", as_index=False)["valor"]
        .sum()
        .sort_values("valor", ascending=False)
    )
    linhas_categorias = [
        [linha["categoria"], formatar_moeda(linha["valor"])]
        for _, linha in ranking_categorias.iterrows()
    ]
    elementos.extend(criar_tabela("Valores por Categoria", ["Categoria", "Valor"], linhas_categorias))

    elementos.append(Paragraph("Deteccao de Anomalias", estilos["Heading2"]))
    elementos.append(
        Paragraph(
            "O metodo IQR destaca valores muito distantes da distribuicao central. "
            "Isso nao indica irregularidade automaticamente, apenas pontos que merecem analise.",
            estilos["Normal"],
        )
    )
    elementos.append(Paragraph(f"Limite superior IQR: {formatar_moeda(resumo_anomalias['limite_superior'])}", estilos["Normal"]))
    elementos.append(Spacer(1, 0.3 * cm))

    top_anomalias = anomalias.head(10)
    if top_anomalias.empty:
        elementos.append(Paragraph("Nenhuma anomalia encontrada pelo metodo IQR.", estilos["Normal"]))
    else:
        linhas_anomalias = [
            [
                str(linha["orgao"])[:45],
                str(linha["categoria"])[:25],
                formatar_moeda(linha["valor"]),
                str(linha["motivo_anomalia"]),
            ]
            for _, linha in top_anomalias.iterrows()
        ]
        elementos.extend(
            criar_tabela(
                "Top 10 Anomalias",
                ["Orgao", "Categoria", "Valor", "Motivo"],
                linhas_anomalias,
            )
        )

    documento.build(elementos)
    return caminho_saida


if __name__ == "__main__":
    caminho = gerar_relatorio_pdf()
    print(f"Relatorio gerado: {caminho}")
