import pandas as pd


def detectar_anomalias_iqr(
    dados: pd.DataFrame,
    coluna_valor: str = "valor",
) -> tuple[pd.DataFrame, dict]:
    # O IQR mede a distancia entre o primeiro quartil (Q1) e o terceiro quartil (Q3).
    # Valores muito abaixo ou acima desse intervalo podem ser tratados como anomalias.
    if dados.empty or coluna_valor not in dados.columns:
        return pd.DataFrame(), {
            "q1": 0,
            "q3": 0,
            "iqr": 0,
            "limite_inferior": 0,
            "limite_superior": 0,
        }

    q1 = dados[coluna_valor].quantile(0.25)
    q3 = dados[coluna_valor].quantile(0.75)
    iqr = q3 - q1

    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr

    anomalias = dados[
        (dados[coluna_valor] < limite_inferior)
        | (dados[coluna_valor] > limite_superior)
    ].copy()

    anomalias["motivo_anomalia"] = anomalias[coluna_valor].apply(
        lambda valor: "abaixo do padrao" if valor < limite_inferior else "acima do padrao"
    )

    resumo = {
        "q1": q1,
        "q3": q3,
        "iqr": iqr,
        "limite_inferior": limite_inferior,
        "limite_superior": limite_superior,
    }

    return anomalias.sort_values(coluna_valor, ascending=False), resumo
