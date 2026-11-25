from estructuras.lista_doble import ListaDoble
from modelo.pedido import Pedido


class Cliente:
    """Devuelve los atributos del cliente"""

    # O(1): Ya qjue registra datos fijos
    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        """Crea un cliente con su código, nombre, teléfono y barrio."""
        # O(1): solo asigna atributos.
        self.codigo = codigo
        self.nombre = nombre
        self.telefono = telefono
        self.barrio = barrio
        self.historial: ListaDoble[Pedido] = ListaDoble()

    def __str__(self) -> str:
        """Devuelve el cliente como un texto legible."""
        # O(1): arma un texto con atributos fijos.
        return (
            f"Cliente #{self.codigo} | {self.nombre} | "
            f"Tel: {self.telefono} | Barrio: {self.barrio}"
        )
