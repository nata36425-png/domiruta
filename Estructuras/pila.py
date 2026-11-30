from typing import Generic, Optional, TypeVar
from estructuras.nodo import Nodo

T = TypeVar("T")


class Pila(Generic[T]):

    def __init__(self) -> None:
        """Creamos la pila vacia"""
        # O(1): Ya que ponemos solo los atributos de la pila
        self._cima: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def apilar(self, dato: T) -> None:
        """Agregamos un elemento a la cima de la pila"""
        # O(1): Inserta el nodo sin recorrer nada

        nuevo = Nodo(dato)
        nuevo._siguiente = self._cima
        self._cima = nuevo
        self._tamano += 1

    def desapilar(self) -> T:
        """Elimina el dato y retorna el dato ubicado en la cima"""
        # O(1) Ya que elimina el nodo de la cima sin recorrer nada

        if self._cima is None:
            raise IndexError("La pila está vácia")

        dato = self._cima._dato
        self._cima = self._cima._siguiente
        self._tamano -= 1

        return dato

    def cima(self) -> T:
        """Retorna el dato que esta en la cima sin hacer nada"""
        # O(1) Ya que accede de una vez a la cima sin recorridos

        if self._cima is None:
            raise IndexError("La pila está vácia")

        return self._cima._dato

    def esta_vacia(self) -> bool:
        """Comprueba si la pila esta vacia"""
        # O(1) Ya que comprueba directamente la cima

        return self._cima is None

    def __len__(self) -> int:
        """Va a retornar la canridad de elementos de la pila"""
        # O(1) Ya que retorna directamente su tamaño

        return self._tamano
