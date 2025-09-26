class Envio:
    def __init__(
        self,
        codigo,
        id_destinatario,
        nombre_destinatario,
        tasa_conversion,
        monto_nominal,
        id_algoritmo_comision,
        id_algoritmo_impositivo,
    ):
        self.codigo = codigo
        self.id_destinatario = id_destinatario
        self.nombre_destinatario = nombre_destinatario
        self.tasa_conversion = tasa_conversion
        self.monto_nominal = monto_nominal
        self.id_algoritmo_comision = id_algoritmo_comision
        self.id_algoritmo_impositivo = id_algoritmo_impositivo

    def __str__(self) -> str:
        s = (
            "Codigo:"
            + str(self.codigo)
            + " id_des: "
            + str(self.id_destinatario)
            + " nombre_destinatario: "
            + str(self.nombre_destinatario)
        )
        s += (
            " tasa: "
            + str(self.tasa_conversion)
            + " monto_nominal: "
            + str(self.monto_nominal)
        )
        s += (
            " id_algo_comision: "
            + str(self.id_algoritmo_comision)
            + " id_algoritmo_impositivo: "
            + str(self.id_algoritmo_impositivo)
        )
        return s

    def moneda_origen(self):
        return int(self.codigo.split("|")[0])

    def moneda_pago(self):
        return int(self.codigo.split("|")[1])

    def id_pago(self):
        return self.codigo.split("|")[2]
