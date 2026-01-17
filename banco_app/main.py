"""
Programa principal
Demuestra herencia, encapsulación y polimorfismo
en un sistema bancario.
"""

from banco_app.modelos.cuenta import Cuenta
from banco_app.modelos.cuenta_ahorros import CuentaAhorros
from banco_app.servicios.banco_servicio import BancoService


def main():
    banco = BancoService()

    cuenta1 = Cuenta("Anderson", 750.0)
    cuenta2 = CuentaAhorros("Viviana", 2500.0, 0.05)

    cuenta1.depositar(200)
    cuenta2.aplicar_interes()

    banco.agregar_cuenta(cuenta1)
    banco.agregar_cuenta(cuenta2)

    banco.mostrar_cuentas()


if __name__ == "__main__":
    main()
