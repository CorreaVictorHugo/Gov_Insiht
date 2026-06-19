import pandas as pd


def normalizar_texto(texto: str) -> str:
    # Padroniza o texto para facilitar a comparacao por palavras-chave.
    return texto.lower().strip()


def responder_pergunta_guiada(dados: pd.DataFrame, pergunta: str) -> str:
    # Esta funcao ainda nao usa IA. Ela responde perguntas fixas com Pandas.
    # A vantagem e que o resultado e previsivel, facil de testar e bom para aprender.
    if dados.empty:
        return "Nao ha dados disponiveis para responder."

    if pergunta == "Qual foi o valor total analisado?":
        valor_total = dados["valor"].sum()
        return f"O valor total analisado foi de R$ {valor_total:,.2f}."

    if pergunta == "Qual orgao teve maior volume de despesas?":
        ranking = dados.groupby("orgao")["valor"].sum().sort_values(ascending=False)
        orgao = ranking.index[0]
        valor = ranking.iloc[0]
        return f"O orgao com maior volume de despesas foi {orgao}, com R$ {valor:,.2f}."

    if pergunta == "Qual categoria concentrou mais recursos?":
        ranking = dados.groupby("categoria")["valor"].sum().sort_values(ascending=False)
        categoria = ranking.index[0]
        valor = ranking.iloc[0]
        return f"A categoria com mais recursos foi {categoria}, com R$ {valor:,.2f}."

    if pergunta == "Qual favorecido recebeu o maior valor?":
        ranking = dados.groupby("favorecido")["valor"].sum().sort_values(ascending=False)
        favorecido = ranking.index[0]
        valor = ranking.iloc[0]
        return f"O favorecido com maior valor acumulado foi {favorecido}, com R$ {valor:,.2f}."

    if pergunta == "Em qual mes houve maior despesa?":
        ranking = dados.groupby("periodo")["valor"].sum().sort_values(ascending=False)
        periodo = ranking.index[0]
        valor = ranking.iloc[0]
        mes_formatado = pd.to_datetime(periodo).strftime("%m/%Y")
        return f"O mes com maior despesa foi {mes_formatado}, com R$ {valor:,.2f}."

    return "Pergunta nao reconhecida."


def responder_chat_dados(dados: pd.DataFrame, pergunta_usuario: str) -> str:
    # Interpreta perguntas livres com regras simples.
    # Esta versao ainda nao usa LLM, entao as respostas continuam baseadas em calculos reais.
    pergunta = normalizar_texto(pergunta_usuario)

    if not pergunta:
        return "Digite uma pergunta sobre os dados."

    if dados.empty:
        return "Nao ha dados disponiveis para responder."

    if "total" in pergunta or "valor analisado" in pergunta:
        return responder_pergunta_guiada(dados, "Qual foi o valor total analisado?")

    if "orgao" in pergunta or "órgao" in pergunta or "ministerio" in pergunta or "ministério" in pergunta:
        if "maior" in pergunta or "mais" in pergunta or "gastou" in pergunta:
            return responder_pergunta_guiada(dados, "Qual orgao teve maior volume de despesas?")

    if "categoria" in pergunta or "area" in pergunta or "área" in pergunta:
        if "maior" in pergunta or "mais" in pergunta or "concentrou" in pergunta:
            return responder_pergunta_guiada(dados, "Qual categoria concentrou mais recursos?")

    if "unidade gestora" in pergunta or "favorecido" in pergunta or "executor" in pergunta:
        if "maior" in pergunta or "mais" in pergunta or "recebeu" in pergunta:
            return responder_pergunta_guiada(dados, "Qual favorecido recebeu o maior valor?")

    if "mes" in pergunta or "mês" in pergunta or "periodo" in pergunta or "período" in pergunta:
        if "maior" in pergunta or "mais" in pergunta:
            return responder_pergunta_guiada(dados, "Em qual mes houve maior despesa?")

    return (
        "Ainda nao consegui interpretar essa pergunta. Tente algo como: "
        "'qual orgao gastou mais?', 'qual categoria concentrou mais recursos?' "
        "ou 'qual foi o valor total?'."
    )


def listar_perguntas_disponiveis() -> list[str]:
    # Lista usada pelo Streamlit para montar o seletor de perguntas.
    return [
        "Qual foi o valor total analisado?",
        "Qual orgao teve maior volume de despesas?",
        "Qual categoria concentrou mais recursos?",
        "Qual favorecido recebeu o maior valor?",
        "Em qual mes houve maior despesa?",
    ]
