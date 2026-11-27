from enum import Enum


class EstadoPedido(Enum):
    """Representa los posibles estados de cada pedido"""

    EN_ESPERA = "EN_ESPERA"
    ASIGNADO = "ASIGNADO"
    ENTREGADO = "ENTREGADO"
    CANCELADO = "CANCELADO"


class Pedido:
    """Devuelve los atributos del pedido"""

    # O(1): Ya que recibe datos fijos

    def __init__(
        self,
        id: int,
        codigo_cliente: int,
        descripcion: str,
        valor: float,
        barrio_destino: str,
        urgente: bool,
    ) -> None:

        self.id = id
        self.codigo_cliente = codigo_cliente
        self.descripcion = descripcion
        self.valor = valor
        self.barrio_destino = barrio_destino
        self.urgente = urgente
        self.estado: EstadoPedido = EstadoPedido.EN_ESPERA

    def __str__(self) -> str:
        "Devuelve el pedido como un texto legible"
        # O(1): arma un texto con atributos fijos.
        marca = " [URGENTE]" if self.urgente else ""
        return (
            f"Pedido #{self.id}{marca} | Cliente: {self.codigo_cliente} | "
            f"{self.descripcion} | ${self.valor} | "
            f"Destino: {self.barrio_destino} | {self.estado.value}"
        )
