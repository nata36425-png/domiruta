from typing import Generic, Optional, T


class Nodo(Generic[T]):
    def __init__(self, dato: T):
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = None


class NodoDoble(Generic[T]):
    def __init__(self, dato: T) -> None:
        self._dato: T = dato
        self._siguiente: Optional[NodoDoble[T]] = None
        self._anterior: Optional[NodoDoble[T]] = None
        
