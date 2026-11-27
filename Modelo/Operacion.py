from typing import Optional, Any


class Operacion:
    """Almacena la información que se necesita para deshacer la operacion"""

    def __init__(
        self, tipo: str, dato_afectado: Any, estado_anterior: Optional[Any] = None
    ) -> None:
        """Guarda la accion, el dato y su estado anterior"""
        # O(1) Asigna los atributos directamente
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estado_anterior = estado_anterior
