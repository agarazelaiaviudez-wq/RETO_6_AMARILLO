"""
Pruebas de saneamiento sobre los datasets originales.
Ruta de entrada: datos/.
"""

from ingesta import IngestorCSV
from saneamiento import (
    SaneadorJuegos, SaneadorRetos, SaneadorAnuncios,
    SaneadorCompras, SaneadorHistorial
)


def test_juegos():
    """Comprueba la eliminación de usuarios sin identificar."""
    ingestor = IngestorCSV("datos/minipuzzles_eventos_juego.csv")

    for datos in ingestor.leer(["user_pseudo_id"]):
        resultado = SaneadorJuegos().sanear(datos)
        assert resultado["user_pseudo_id"].isna().sum() == 0


def test_retos():
    """Comprueba la eliminación de usuarios sin identificar."""
    ingestor = IngestorCSV("datos/minipuzzles_eventos_retos.csv")

    for datos in ingestor.leer(["user_pseudo_id"]):
        resultado = SaneadorRetos().sanear(datos)
        assert resultado["user_pseudo_id"].isna().sum() == 0


def test_anuncios():
    """Comprueba la identificación de usuarios."""
    ingestor = IngestorCSV("datos/minipuzzles_eventos_anuncios.csv")

    for datos in ingestor.leer(["user_pseudo_id"]):
        resultado = SaneadorAnuncios().sanear(datos)
        assert resultado["usuario_identificado"].isin([0, 1]).all()


def test_compras():
    """Comprueba la normalización de los minijuegos."""
    ingestor = IngestorCSV("datos/minipuzzles_eventos_compra.csv")

    for datos in ingestor.leer(["sub_placement"], tipos={"sub_placement": "string"}):
        resultado = SaneadorCompras().sanear(datos)
        assert not resultado["sub_placement"].eq("none").any()


def test_historial():
    """Comprueba la normalización de los segmentos."""
    ingestor = IngestorCSV("datos/minipuzzles_historial_compras.csv")

    for datos in ingestor.leer(["purchase_segment"]):
        resultado = SaneadorHistorial().sanear(datos)
        assert not resultado["purchase_segment"].eq("MAX").any()