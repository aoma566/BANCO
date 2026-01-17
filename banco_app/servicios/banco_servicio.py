from typing import List
from banco_app.modelos.cuenta import Cuenta


class BancoService:
    """
    Servicio que gestiona las cuentas del banco.
    """

    def __init__(self):
        self.cuentas: List[Cuenta] = []

    def agregar_cuenta(self, cuenta: Cuenta) -> None:
        self.cuentas.append(cuenta)

    def mostrar_cuentas(self) -> None:
        print("\n=== CUENTAS REGISTRADAS ===")
        for cuenta in self.cuentas:
            print(cuenta)
