"""
Dataset de entrada: ficheros CSV del Reto 6.
Ruta de entrada: carpeta datos/.
"""

import pandas as pd


class ErrorIngesta(Exception):
    """Excepción propia para errores de lectura de datos."""


class IngestorCSV:
    """Clase encargada de la lectura de ficheros CSV.

    :param ruta: Ruta del fichero CSV.
    """

    def __init__(self, ruta):
        self.ruta = ruta

    def obtener_columnas(self):
        """Obtiene los nombres de las columnas del fichero CSV.

        :return: Lista con los nombres de las columnas.
        :raises ErrorIngesta: Si se produce un error de lectura.
        """

        try:
            columnas = pd.read_csv(
                self.ruta,
                nrows=0
            ).columns.tolist()

            return columnas

        except (OSError, ValueError) as error:
            raise ErrorIngesta(
                f"Error al obtener las columnas de {self.ruta}: {error}"
            ) from error

    def leer(self, columnas, bloques=100000, tipos=None):
        """Lee un fichero CSV por bloques.

        :param columnas: Columnas que se desean importar.
        :param bloques: Número de filas por bloque.
        :param tipos: Diccionario opcional de tipos de datos.
        :return: Iterador de bloques del dataset.
        :raises ErrorIngesta: Si se produce un error de lectura.
        """

        try:
            tipos_datos = {"user_pseudo_id": "string"}

            if tipos is not None:
                tipos_datos.update(tipos)

            with pd.read_csv(
                self.ruta,
                usecols=columnas,
                chunksize=bloques,
                dtype=tipos_datos
            ) as lector:

                yield from lector

        except (OSError, ValueError) as error:
            raise ErrorIngesta(
                f"Error al leer {self.ruta}: {error}"
            ) from error

        