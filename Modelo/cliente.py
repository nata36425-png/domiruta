from estructuras.lista_enlazada import ListaEnlazada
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
        self.historial: ListaEnlazada[Pedido] = ListaEnlazada()

    def __str__(self) -> str:
        """Devuelve el cliente como un texto legible."""
        # O(1): arma un texto con atributos fijos.
        return (
            f"Cliente #{self.codigo} | {self.nombre} | "
            f"Tel: {self.telefono} | Barrio: {self.barrio}"
        )

    def __lt__(self, otro: "Cliente") -> bool:
        """Compara si un cliente tiene un código menor que otro."""
        # O(1): Compara dos códigos.
        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        "Comparamos dos clientes mediante su código"
        # O (1): Verifica el tipo y compara los códigos

        if not isinstance(otro, Cliente):
            return False
        return self.codigo == otro.codigo
