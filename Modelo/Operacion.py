from typing import Optional, Any
from modelo.cliente import Cliente


class Operacion:
    """Almacena la información que se necesita para deshacer la operacion"""

    def __init__(
        self,
        tipo: str,
        dato_afectado: Any,
        estado_anterior: Optional[Any] = None,
        posicion_anterior: Optional[int] = None,
        cliente: Optional[Cliente] = None,
    ) -> None:
        """Guarda la accion, el dato y su estado anterior"""
        # O(1) Asigna los atributos directamente
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estado_anterior = estado_anterior
        self.posicion_anterior = posicion_anterior
        self.cliente = cliente
