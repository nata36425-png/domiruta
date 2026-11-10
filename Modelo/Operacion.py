from typing import Optional, Any


class Operacion:
    """Se aplica para deshacer la operacion"""

    def __init__(
        self, tipo: str, dato_afectado: Any, estado_anterior: Optional[Any] = None
    ) -> None:
        """Guarda la accion, el dato y su cambio"""
        # O(1) Solo guarda atributos
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estado_anterior = estado_anterior
