from banco_app.modelos.cuenta import Cuenta


class CuentaAhorros(Cuenta):
    """
    Clase derivada que hereda de Cuenta.
    Aplica herencia y polimorfismo.
    """

    def __init__(self, titular: str, saldo: float, interes: float):
        super().__init__(titular, saldo)
        self.interes = interes

    def aplicar_interes(self) -> None:
        self._saldo += self._saldo * self.interes

    def __str__(self) -> str:
        return (
            f"Titular: {self.titular} | "
            f"Saldo: ${self._saldo:.2f} | "
            f"Interés: {self.interes * 100:.1f}%"
        )
