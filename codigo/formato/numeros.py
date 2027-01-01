"""Los números, como se escriben en español. Un resultado es cualquier cosa con «valor», «desde» y «hasta»."""


def num(valor, decimales=2):
    """'−0,35', con coma y signo menos de verdad. Los miles, con espacio a partir de 10 000."""
    texto = f"{valor:,.{decimales}f}" if abs(valor) >= 10000 else f"{valor:.{decimales}f}"
    if float(texto.replace(",", "")) == 0:
        texto = texto.lstrip("-")
    return texto.replace(",", "\u00a0").replace(".", ",").replace("-", "−")


def intervalo(resultado, decimales=2, por=1):
    """'[0,53; 0,80]'. Con por=100, en tanto por ciento."""
    return f"[{num(por * resultado['desde'], decimales)};\u00a0{num(por * resultado['hasta'], decimales)}]"


def con_intervalo(resultado, decimales=2):
    """'0,69 [0,62; 0,75]'."""
    return f"{num(resultado['valor'], decimales)} {intervalo(resultado, decimales)}"


def valor_p(p):
    return "*p* < 0,001" if p < 0.001 else f"*p* = {num(p, 3)}"


def eje_con_coma(x, _=None):
    """Para los ejes: eje.xaxis.set_major_formatter(eje_con_coma)."""
    return f"{x:g}".replace(".", ",").replace("-", "−")
