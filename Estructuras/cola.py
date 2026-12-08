from typing import Generic, Optional, TypeVar
from estructuras.nodo import Nodo

T = TypeVar("T")


class Cola(Generic[T]):
    """Cola FIFO implementada con nodos enlazados."""

    def __init__(self) -> None:
        """Inicializamos la cola vacia"""
        # O(1)
        self._frente: Optional[Nodo[T]] = None
        self._fin: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def encolar(self, dato: T) -> None:
        """Agrega un dato al final de la cola."""
        # O(1): usa la referencia al fin, sin recorrer nada
        nuevo = Nodo(dato)
        if self._tamano == 0:
            self._frente = nuevo
            self._fin = nuevo
        else:
            self._fin._siguiente = nuevo
            self._fin = nuevo
        self._tamano += 1

    def desencolar(self) -> T:
        """Saca y retorna el dato del frente de la cola."""
        # O(1): solo mueve la referencia al frente
        if self._frente is None:
            raise IndexError("La cola está vacía")
        dato = self._frente._dato
        self._frente = self._frente._siguiente
        if self._frente is None:
            self._fin = None
        self._tamano -= 1
        return dato

    def frente(self) -> T:
        """Retorna el dato del frente sin sacarlo."""
        # O(1): solo lee la referencia al frente
        if self._frente is None:
            raise IndexError("La cola está vacía")
        return self._frente._dato

    def esta_vacia(self) -> bool:
        """Retorna True si la cola no tiene elementos."""
        # O(1)
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna el número de elementos."""
        # O(1)
        return self._tamano

    def __str__(self) -> str:
        """Muestra la cola como texto, del frente al fin."""
        # O(n): recorre todos los nodos
        if self.esta_vacia():
            return "[]"
        texto = ""
        actual = self._frente
        while actual is not None:
            if texto:
                texto += " -> "
            texto += str(actual._dato)
            actual = actual._siguiente
        return texto
