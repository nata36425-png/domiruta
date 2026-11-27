from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class Nodo(Generic[T]):
    """Creamos el Nodo"""

    # O(1): Ya que es la estrructura creada e inicializa el dato y su referencia al proximo nodo
    def __init__(self, dato: T):
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = None
