from typing import Generic, Optional, T


class Nodo(Generic[T]):
    """Creamos el Nodo"""

    # O(1): Ya que es la estrructura creada
    def __init__(self, dato: T):
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = None


class NodoDoble(Generic[T]):
    """Creamos el nodo con dos punteros"""

    # O(1): Ya que solo se crea la estructura
    def __init__(self, dato: T) -> None:
        self._dato: T = dato
        self._siguiente: Optional[NodoDoble[T]] = None
        self._anterior: Optional[NodoDoble[T]] = None
