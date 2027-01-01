"""Las fórmulas de las proposiciones del artículo, para comprobarlas y dibujarlas.

Notación: H es el gasto en vivienda con todo el imputado, I el imputado, z el resto del gasto,
X = H + z y M = X - I. Las e son elasticidades sobre un mismo eje de recursos t.
"""
import numpy as np


def elasticidad_gasto(e_vivienda, e_resto, cuota):
    """Elasticidad gasto a partir de las elasticidades sobre un eje cualquiera (proposición 1)."""
    return e_vivienda / (cuota * e_vivienda + (1 - cuota) * e_resto)


def umbral_de_clase(e_sin, e_resto, e_imputado):
    """Parte imputada de la vivienda desde la que un bien de lujo sin imputar pasa a necesario."""
    return (e_sin - e_resto) / (e_sin - e_imputado)


def cuota_sin_imputar(alfa, beta, monetario, dotacion):
    """Cuota de vivienda sin el imputado si las preferencias son AIDS sobre el gasto completo."""
    x = monetario + dotacion
    return (x * (alfa + beta * np.log(x)) - dotacion) / monetario


def mezcla(alfa, beta, mu, theta, t):
    """AIDS con tenencia: cuota agregada, pendiente (intensiva y de composición) y curvatura."""
    indice = mu + theta * t
    p = np.exp(indice - indice.max())
    p /= p.sum()
    w = alfa + beta * t
    desvio = theta - p @ theta
    intensivo, composicion = p @ beta, p @ (desvio * w)
    curvatura = 2 * p @ (desvio * beta) + p @ (desvio ** 2 * (w - p @ w))
    return p @ w, intensivo, composicion, curvatura


def elasticidad_imputada(e, cuota, parte):
    """La que se mide si la imputación pierde «parte» de la covarianza con los recursos (proposición 5)."""
    return e * (1 - parte) / (1 - parte * cuota * e)


def elasticidad_verdadera(e, cuota, parte):
    """La inversa. Aquí parte es la fracción de la covarianza verdadera que se ha perdido."""
    return e / (1 - parte * (1 - cuota * e))


def umbral_lambda(e, cuota):
    """Parte perdida desde la que un bien necesario según la imputación sería de lujo sin ella."""
    return (1 - e) / (1 - cuota * e)
