from pathlib import Path
import re


BASE_DIR = Path(__file__).resolve().parents[1]
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"
EXTENSOES_SUPORTADAS = {".md", ".txt", ".pdf"}


def normalizar_texto(texto: str) -> str:
    # Deixa o texto em minusculo e remove caracteres que atrapalham a comparacao.
    return re.sub(r"[^a-zA-Z0-9À-ÿ\s]", " ", texto.lower())


def tokenizar(texto: str) -> set[str]:
    # Quebra o texto em palavras e remove termos muito curtos.
    return {palavra for palavra in normalizar_texto(texto).split() if len(palavra) > 3}


def carregar_documentos(pasta: Path = DOCUMENTS_DIR) -> list[dict]:
    # Le arquivos markdown, texto e PDF da pasta de documentos.
    documentos = []

    for caminho in sorted(pasta.glob("*")):
        if caminho.suffix.lower() not in EXTENSOES_SUPORTADAS:
            continue

        conteudo = extrair_texto(caminho)
        if not conteudo.strip():
            continue

        documentos.append(
            {
                "arquivo": caminho.name,
                "caminho": str(caminho),
                "conteudo": conteudo,
            }
        )

    return documentos


def extrair_texto(caminho: Path) -> str:
    # Cada tipo de arquivo precisa de uma estrategia diferente de leitura.
    if caminho.suffix.lower() in {".md", ".txt"}:
        return caminho.read_text(encoding="utf-8", errors="ignore")

    if caminho.suffix.lower() == ".pdf":
        return extrair_texto_pdf(caminho)

    return ""


def extrair_texto_pdf(caminho: Path) -> str:
    # Usa pypdf quando estiver instalado. Se nao estiver, o app continua funcionando.
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            return ""

    leitor = PdfReader(str(caminho))
    paginas = []
    for pagina in leitor.pages:
        paginas.append(pagina.extract_text() or "")

    return "\n\n".join(paginas)


def salvar_documento_enviado(nome_arquivo: str, conteudo: bytes) -> Path:
    # Salva uploads do Streamlit dentro de data/documents para entrarem na busca.
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    nome_seguro = Path(nome_arquivo).name
    destino = DOCUMENTS_DIR / nome_seguro
    destino.write_bytes(conteudo)
    return destino


def dividir_em_trechos(documento: dict) -> list[dict]:
    # Usa blocos separados por linha em branco como trechos simples de recuperacao.
    partes = [parte.strip() for parte in documento["conteudo"].split("\n\n") if parte.strip()]

    return [
        {
            "arquivo": documento["arquivo"],
            "trecho": parte,
        }
        for parte in partes
    ]


def buscar_trechos(pergunta: str, limite: int = 3) -> list[dict]:
    # Recupera os trechos com maior sobreposicao de palavras com a pergunta.
    termos_pergunta = tokenizar(pergunta)

    if not termos_pergunta:
        return []

    candidatos = []
    for documento in carregar_documentos():
        for trecho in dividir_em_trechos(documento):
            termos_trecho = tokenizar(trecho["trecho"])
            pontuacao = len(termos_pergunta.intersection(termos_trecho))

            if pontuacao > 0:
                candidatos.append({**trecho, "pontuacao": pontuacao})

    return sorted(candidatos, key=lambda item: item["pontuacao"], reverse=True)[:limite]


def responder_com_documentos(pergunta: str) -> dict:
    # Monta uma resposta curta usando os trechos encontrados.
    trechos = buscar_trechos(pergunta)

    if not trechos:
        return {
            "resposta": "Nao encontrei trechos relevantes nos documentos locais.",
            "trechos": [],
        }

    contexto = " ".join(trecho["trecho"] for trecho in trechos[:2])
    resposta = (
        "Com base nos documentos locais, encontrei este contexto: "
        f"{contexto}"
    )

    return {
        "resposta": resposta,
        "trechos": trechos,
    }
