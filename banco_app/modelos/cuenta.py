class Cuenta:
    """
    Clase base que representa una cuenta bancaria.
    Aplica encapsulación usando atributos protegidos.
    """

    def __init__(self, titular: str, saldo: float):
        self.titular = titular
        self._saldo = saldo  # atributo encapsulado

    def depositar(self, monto: float) -> None:
        self._saldo += monto

    def retirar(self, monto: float) -> None:
        if monto <= self._saldo:
            self._saldo -= monto
        else:
            print("Saldo insuficiente")

    def __str__(self) -> str:
        return f"Titular: {self.titular} | Saldo: ${self._saldo:.2f}"
