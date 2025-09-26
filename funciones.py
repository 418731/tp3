from envio import Envio
import os


def menu():
    print("-" * 50)
    print("1. Cargar Envios")
    print("2. Mostrar Resultados")
    print("0. Salir")
    print("-" * 50)


def calcular_monto_base(id_algo, monto):
    comision = 0
    if id_algo == 1:  # ARS
        comision = 0.09
    elif id_algo == 2:  # USD
        if monto > 80000:
            comision = 0.078
        elif 50000 <= monto < 80000:
            comision = 0.05
    elif id_algo == 3:  # EUR - GBP
        if monto > 25000:
            comision = 0.06
        return monto - (100 + monto * comision)
    elif id_algo == 4:  # JPY
        if monto <= 100000:
            return monto - 500
        else:
            return monto - 1000
    elif id_algo == 5:  # ARS
        if monto >= 500000:
            comision = 0.07
        if 50000 < monto * comision:
            return 50000
    return monto - monto * comision


def calcular_monto_final(id_algo, monto):
    impuesto = 0
    if id_algo == 1 and monto > 300000:
        excedente = monto - 300000
        impuesto = excedente * 0.25
    if id_algo == 2:
        if monto < 50000:
            impuesto = 50
        else:
            impuesto = 100
    else:
        impuesto = monto * 0.03
    return monto - impuesto


def cargar_envios(fp):
    envios = []
    if not os.path.exists(fp):
        return None
    f = open(fp, "rt")
    for l in f.readlines():
        (
            codigo,
            id_destinatario,
            nombre_destinatario,
            tasa_conversion,
            monto_nominal,
            id_algoritmo_comision,
            id_algoritmo_impositivo,
        ) = l.split(",")
        envio = Envio(
            codigo,
            id_destinatario,
            nombre_destinatario,
            tasa_conversion,
            int(monto_nominal),
            id_algoritmo_comision,
            id_algoritmo_impositivo,
        )
        envios.append(envio)
    f.close()
    return envios


def descuento(envio):
    mb = calcular_monto_base(envio.id_algoritmo_comision, envio.monto_nominal)
    total = calcular_monto_final(envio.id_algoritmo_impositivo, mb)
    return envio.monto_nominal - total


def mayor_descuento(env):
    descuento_mayor = 0
    envio_mayor = env[0]
    for e in env:
        desc = descuento(e)
        if desc > descuento_mayor:
            descuento_mayor = desc
            envio_mayor = e
    return (envio_mayor.id_pago(), desc)


def pct_promedio(env):
    suma_pct = 0
    for e in env:
        final = calcular_monto_final(e.id_algoritmo_impositivo, e.monto_nominal)
        pct = porcentaje(final, e.monto_nominal)
        suma_pct += pct
    return promedio(suma_pct, len(env))


def porcentaje(a, b):
    if b == 0:
        return 0
    return a * 100 // b


def promedio(a, b):
    if b == 0:
        return 0
    return a // b
