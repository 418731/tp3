from funciones import *


def principal():
    env = []
    opt = -1

    while opt != 0:
        menu()
        opt = int(input("Ingrese opción: "))
        print("-" * 50)

        if opt == 1:
            env = cargar_envios("./envios.csv")
            if env is None:
                print("El archivo no existe")
                continue
            distintas = 0
            for a in env:
                if a.moneda_origen() != a.moneda_pago():
                    distintas += 1
            print("r1.1:", len(env))
            print("r1.2:", distintas)

        if opt == 2 and env:
            id_pago, descuento = mayor_descuento(env)
            print("r2.1:", pct_promedio(env))  # Revisar
            print("r2.2:", id_pago)
            print("r2.3:", descuento)


if __name__ == "__main__":
    principal()
