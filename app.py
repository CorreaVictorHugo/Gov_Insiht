import plotly.express as px
import streamlit as st

from anomaly_detection.detectar_anomalias import detectar_anomalias_iqr
from chatbot.perguntas_guiadas import (
    listar_perguntas_disponiveis,
    responder_chat_dados,
    responder_pergunta_guiada,
)
from dashboard.contratos import calcular_kpis_contratos, carregar_contratos
from dashboard.dados import calcular_kpis, carregar_despesas
from dashboard.fontes import listar_fontes_projeto
from rag.busca_documentos import responder_com_documentos, salvar_documento_enviado
from reports.gerar_relatorio import gerar_relatorio_pdf


def formatar_moeda(valor: float) -> str:
    # Formata valores no padrao brasileiro sem depender da configuracao do sistema.
    texto = f"R$ {valor:,.2f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_numero(valor: int) -> str:
    # Deixa contagens grandes mais faceis de ler no dashboard.
    return f"{valor:,}".replace(",", ".")


st.set_page_config(
    page_title="GovInsight AI",
    page_icon="GI",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.35rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

dados = carregar_despesas()
contratos = carregar_contratos()

st.title("GovInsight AI")
st.caption("Analise de transparencia publica com dados, documentos e relatorios")

if dados.empty:
    st.warning(
        "Nenhum dado encontrado. Rode `python etl/processar_despesas_oficiais.py` "
        "para gerar o banco SQLite com a base oficial."
    )
    st.stop()

tipo_base = dados["tipo_base"].iloc[0] if "tipo_base" in dados.columns else "desconhecida"
fonte_dados = dados["fonte_dados"].iloc[0] if "fonte_dados" in dados.columns else "Fonte nao informada"

with st.sidebar:
    st.header("Filtros")
    st.caption(f"Fonte: {fonte_dados}")

    orgaos = sorted(dados["orgao"].dropna().unique())
    categorias = sorted(dados["categoria"].dropna().unique())

    filtro_orgao = st.multiselect("Orgao", orgaos, default=orgaos)
    filtro_categoria = st.multiselect("Categoria", categorias, default=categorias)

    st.divider()
    st.write("Etapa atual: **10 - Contratos**")
    st.write("Base: **oficial**" if tipo_base == "oficial" else "Base: **didatica**")

dados_filtrados = dados[
    dados["orgao"].isin(filtro_orgao) & dados["categoria"].isin(filtro_categoria)
]

if tipo_base == "oficial":
    st.success(f"Base oficial carregada: {fonte_dados}")
else:
    st.warning("Os dados carregados sao didaticos e devem ser usados apenas para teste.")

col_etapa, col_status, col_custo = st.columns(3)
col_etapa.metric("Etapa atual", "10")
col_status.metric("Status", "Contratos")
col_custo.metric("Custo", "R$ 0")

with st.expander("Etapa atual do projeto"):
    st.write(
        "**Etapa 10 - Modulo de Contratos Publicos**\n\n"
        "Nesta etapa, o projeto passa a analisar contratos, fornecedores, modalidades "
        "e concentracao de valores. Esse modulo aumenta a aplicabilidade pratica do "
        "GovInsight AI para auditoria, compras publicas e controle social."
    )

kpis = calcular_kpis(dados_filtrados)
anomalias, resumo_anomalias = detectar_anomalias_iqr(dados_filtrados)

aba_visao, aba_analise, aba_contratos, aba_anomalias, aba_chat, aba_docs, aba_relatorio, aba_fontes, aba_dados = st.tabs(
    [
        "Visao geral",
        "Analise",
        "Contratos",
        "Anomalias",
        "Chat",
        "Documentos",
        "Relatorio",
        "Fontes",
        "Dados",
    ]
)

with aba_visao:
    st.subheader("Indicadores Gerais")

    kpi1, kpi2, kpi3 = st.columns(3)
    kpi1.metric("Valor total pago", formatar_moeda(kpis["valor_total"]))
    kpi2.metric("Registros", formatar_numero(kpis["total_registros"]))
    kpi3.metric("Orgaos", formatar_numero(kpis["total_orgaos"]))

    kpi4, kpi5, kpi6 = st.columns(3)
    kpi4.metric("Valor medio", formatar_moeda(kpis["ticket_medio"]))
    kpi5.metric("Maior despesa", formatar_moeda(kpis["maior_despesa"]))
    kpi6.metric("Menor despesa", formatar_moeda(kpis["menor_despesa"]))

    destaque1, destaque2 = st.columns(2)
    destaque1.metric(
        "Orgao que mais gastou",
        kpis["orgao_maior_gasto"],
        formatar_moeda(kpis["valor_orgao_maior_gasto"]),
    )
    destaque2.metric(
        "Categoria lider",
        kpis["categoria_maior_gasto"],
        formatar_moeda(kpis["valor_categoria_maior_gasto"]),
    )

    st.info(
        "O total considera o valor pago liquido da base oficial, incluindo registros "
        "negativos que podem representar estornos ou ajustes."
    )

with aba_analise:
    st.subheader("Analise Exploratoria")

    evolucao = (
        dados_filtrados.groupby("periodo", as_index=False)["valor"]
        .sum()
        .sort_values("periodo")
    )
    por_orgao = (
        dados_filtrados.groupby("orgao", as_index=False)["valor"]
        .sum()
        .sort_values("valor", ascending=False)
        .head(15)
    )
    por_categoria = (
        dados_filtrados.groupby("categoria", as_index=False)["valor"]
        .sum()
        .sort_values("valor", ascending=False)
    )

    grafico_linha = px.line(
        evolucao,
        x="periodo",
        y="valor",
        markers=True,
        title="Evolucao mensal das despesas",
        template="plotly_white",
    )
    grafico_barras = px.bar(
        por_orgao,
        x="valor",
        y="orgao",
        orientation="h",
        title="Top 15 orgaos por valor pago",
        template="plotly_white",
    )
    grafico_barras.update_layout(yaxis={"categoryorder": "total ascending"})

    grafico_categorias = px.bar(
        por_categoria,
        x="categoria",
        y="valor",
        title="Despesas por categoria economica",
        template="plotly_white",
    )

    st.plotly_chart(grafico_linha, use_container_width=True)
    st.plotly_chart(grafico_barras, use_container_width=True)
    st.plotly_chart(grafico_categorias, use_container_width=True)

with aba_contratos:
    st.subheader("Contratos Publicos")

    if contratos.empty:
        st.warning(
            "Nenhum contrato encontrado. Rode `python etl/processar_contratos.py` "
            "para criar a tabela de contratos."
        )
    else:
        kpis_contratos = calcular_kpis_contratos(contratos)

        c1, c2, c3 = st.columns(3)
        c1.metric("Valor contratado", formatar_moeda(kpis_contratos["valor_total"]))
        c2.metric("Contratos", formatar_numero(kpis_contratos["total_contratos"]))
        c3.metric("Fornecedores", formatar_numero(kpis_contratos["fornecedores"]))

        c4, c5, c6 = st.columns(3)
        c4.metric(
            "Orgao que mais contratou",
            kpis_contratos["orgao_maior_contratacao"],
            formatar_moeda(kpis_contratos["valor_orgao_maior_contratacao"]),
        )
        c5.metric(
            "Fornecedor lider",
            kpis_contratos["fornecedor_lider"],
            formatar_moeda(kpis_contratos["valor_fornecedor_lider"]),
        )
        c6.metric("Concentracao Top 5", f"{kpis_contratos['concentracao_top5']:.1%}")

        por_fornecedor = (
            contratos.groupby("fornecedor", as_index=False)["valor_contrato"]
            .sum()
            .sort_values("valor_contrato", ascending=False)
            .head(10)
        )
        por_modalidade = (
            contratos.groupby("modalidade", as_index=False)["valor_contrato"]
            .sum()
            .sort_values("valor_contrato", ascending=False)
        )

        grafico_fornecedores = px.bar(
            por_fornecedor,
            x="valor_contrato",
            y="fornecedor",
            orientation="h",
            title="Top fornecedores por valor contratado",
            template="plotly_white",
        )
        grafico_fornecedores.update_layout(yaxis={"categoryorder": "total ascending"})

        grafico_modalidades = px.bar(
            por_modalidade,
            x="modalidade",
            y="valor_contrato",
            title="Valores por modalidade de contratacao",
            template="plotly_white",
        )

        st.plotly_chart(grafico_fornecedores, use_container_width=True)
        st.plotly_chart(grafico_modalidades, use_container_width=True)

        contratos_para_iqr = contratos.rename(columns={"valor_contrato": "valor"})
        anomalias_contratos, _ = detectar_anomalias_iqr(contratos_para_iqr)
        st.metric("Contratos fora do padrao", formatar_numero(len(anomalias_contratos)))
        st.caption(
            "Nesta primeira versao, a base de contratos e didatica. A proxima evolucao "
            "e substituir por uma base oficial de contratos publicos."
        )

        st.dataframe(contratos, use_container_width=True)

with aba_anomalias:
    st.subheader("Deteccao de Anomalias")

    col_limite, col_total = st.columns(2)
    col_limite.metric("Limite superior IQR", formatar_moeda(resumo_anomalias["limite_superior"]))
    col_total.metric("Anomalias encontradas", formatar_numero(len(anomalias)))

    st.caption(
        "O metodo IQR destaca valores fora do padrao estatistico. Isso nao indica "
        "irregularidade automaticamente; indica pontos que merecem investigacao."
    )

    if anomalias.empty:
        st.success("Nenhuma despesa fora do padrao foi encontrada com a regra IQR.")
    else:
        st.dataframe(
            anomalias[
                [
                    "periodo",
                    "orgao",
                    "categoria",
                    "favorecido",
                    "uf",
                    "valor",
                    "motivo_anomalia",
                ]
            ],
            use_container_width=True,
        )

with aba_chat:
    st.subheader("Perguntas Guiadas")

    pergunta_escolhida = st.selectbox(
        "Escolha uma pergunta sobre os dados",
        listar_perguntas_disponiveis(),
    )
    resposta = responder_pergunta_guiada(dados_filtrados, pergunta_escolhida)
    st.info(resposta)

    st.subheader("Chat com Dados")
    pergunta_livre = st.text_input(
        "Digite uma pergunta",
        placeholder="Exemplo: qual orgao gastou mais?",
    )

    if pergunta_livre:
        resposta_chat = responder_chat_dados(dados_filtrados, pergunta_livre)
        st.chat_message("user").write(pergunta_livre)
        st.chat_message("assistant").write(resposta_chat)

with aba_docs:
    st.subheader("RAG com Documentos")

    documento_enviado = st.file_uploader(
        "Adicionar documento para consulta",
        type=["txt", "md", "pdf"],
    )

    if documento_enviado is not None:
        caminho_salvo = salvar_documento_enviado(
            documento_enviado.name,
            documento_enviado.getvalue(),
        )
        st.success(f"Documento salvo para consulta: {caminho_salvo.name}")

    pergunta_documento = st.text_input(
        "Pergunte sobre conceitos de licitacoes e transparencia",
        placeholder="Exemplo: o que e dispensa de licitacao?",
    )

    if pergunta_documento:
        resultado_rag = responder_com_documentos(pergunta_documento)
        st.write(resultado_rag["resposta"])

        if resultado_rag["trechos"]:
            with st.expander("Trechos recuperados"):
                for trecho in resultado_rag["trechos"]:
                    st.markdown(f"**Fonte:** `{trecho['arquivo']}`")
                    st.write(trecho["trecho"])

with aba_relatorio:
    st.subheader("Relatorio Executivo")
    st.write("Gere um PDF com KPIs, rankings e anomalias da base carregada.")

    if st.button("Gerar relatorio PDF"):
        try:
            caminho_relatorio = gerar_relatorio_pdf()
            st.success(f"Relatorio gerado: {caminho_relatorio.name}")
            with open(caminho_relatorio, "rb") as arquivo_pdf:
                st.download_button(
                    "Baixar relatorio",
                    data=arquivo_pdf,
                    file_name=caminho_relatorio.name,
                    mime="application/pdf",
                )
        except ValueError as erro:
            st.error(str(erro))

with aba_fontes:
    st.subheader("Fontes e Arquivos")
    st.write(
        "Esta area mostra os principais arquivos usados pelo projeto: dados brutos, "
        "dados tratados, banco SQLite, documentos e relatorios."
    )

    st.dataframe(listar_fontes_projeto(), use_container_width=True)

    st.info(
        "Despesas: arquivo oficial CSV baixado do Portal da Transparencia. "
        "Contratos: JSON coletado pela API oficial e transformado pelo ETL."
    )

with aba_dados:
    st.subheader("Dados Tratados")
    st.dataframe(dados_filtrados, use_container_width=True)
