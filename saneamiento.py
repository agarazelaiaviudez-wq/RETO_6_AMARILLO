"""
# Datasets de entrada: eventos de juego, retos, anuncios, compras e historial de compras.
# Ruta de entrada: datos/.
"""


class SaneadorBase:     #Clase para realizar operaciones comunes de limpieza.
    """"""

    def eliminar_columnas(self, datos, columnas):     #Elimina las columnas innecesarias
        return datos.drop(columns=columnas)

    def eliminar_duplicados(self, datos):     #Elimina los registros duplicados
        return datos.drop_duplicates()

    def marcar_usuario(self, datos):    #Identifica los registros asociados a usuarios conocidos   
        datos["usuario_identificado"] = (datos["user_pseudo_id"].notna().astype("int8"))

        return datos    #Devuelve el dataframe con el indicador de identificación

    def clasificar_cliente(self, datos):    #Clasifica y normaliza a los usuarios según su tipo de cliente

        mapa_clientes = {
            "normal": "Free",
            "free": "Free",
            "free_consumibles": "Free",
            "vip": "VIP",
            "vip_consumibles": "VIP",
            "playpass": "Play Pass",
            "-1": "desconocido"
        }

        user_type = (
            datos["user_type"]
            .astype("string")
            .str.strip()
            .str.lower())

        datos["tipo_cliente"] = (user_type.map(mapa_clientes).fillna("desconocido"))

        datos["subtipo_cliente"] = (user_type.replace("-1", "desconocido").fillna("desconocido"))

        return datos

    def normalizar_plataforma(self, datos):     #Normaliza el sistema operativo del dispositivo

        mapa_plataforma = {
            "android": "android",
            "ios": "ios"}

        datos["plataforma"] = (
            datos["device_os"]
            .astype("string")
            .str.strip()
            .str.lower()
            .map(mapa_plataforma)
            .fillna("desconocido")
        )

        return datos    #DataFrame con la columna actualizada


class SaneadorJuegos(SaneadorBase):
    """Saneamiento específico de los eventos de juego."""

    def sanear(self, datos):
        """Elimina los registros sin identificador de usuario.

        :param datos: DataFrame de juegos.
        :return: DataFrame con usuarios identificados.
        """

        return datos.dropna(subset=["user_pseudo_id"])


class SaneadorRetos(SaneadorBase):
    """Saneamiento específico de los eventos de retos."""

    def sanear(self, datos):
        """Elimina los registros sin identificador de usuario.

        :param datos: DataFrame de retos.
        :return: DataFrame con usuarios identificados.
        """

        return datos.dropna(subset=["user_pseudo_id"])


class SaneadorAnuncios(SaneadorBase):
    """Saneamiento específico de los eventos de anuncios."""

    def sanear(self, datos):
        """Identifica los anuncios asociados a usuarios conocidos.

        :param datos: DataFrame de anuncios.
        :return: DataFrame con el indicador de identificación.
        """

        datos = self.marcar_usuario(datos)

        return datos


class SaneadorCompras(SaneadorBase):
    """Saneamiento específico de los eventos de compra."""

    def sanear(self, datos):
        """Normaliza el contexto de las compras.

        :param datos: DataFrame de compras.
        :return: DataFrame con las categorías normalizadas.
        """

        datos["sub_placement"] = (
            datos["sub_placement"]
            .str.lower()
            .str.strip()
            .replace("none", "sin_minijuego")
        )

        if "user_pseudo_id" in datos.columns:
            datos = self.marcar_usuario(datos)

        return datos


class SaneadorHistorial(SaneadorBase):
    """Saneamiento específico del historial de compras."""

    def sanear(self, datos):
        """Normaliza los segmentos de compra.

        :param datos: DataFrame del historial.
        :return: DataFrame con los segmentos normalizados.
        """

        datos["purchase_segment"] = (
            datos["purchase_segment"]
            .replace({"MAX": "VIP"})
        )

        return datos