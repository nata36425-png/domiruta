from typing import Generic, TypeVar
from estructuras.cola import Cola

T = TypeVar("T")


class ColaPrioridad(Generic[T]):
    """Cola de prioridad con dos colas internas: urgentes y normales."""

    def __init__(self) -> None:
        # O(1)
        self._urgentes: Cola[T] = Cola()
        self._normales: Cola[T] = Cola()

    def encolar(self, dato: T, urgente: bool) -> None:
        """Agrega un dato a la cola urgente o normal según su prioridad."""
        # O(1): solo encola en una de las dos colas internas
        if urgente:
            self._urgentes.encolar(dato)
        else:
            self._normales.encolar(dato)

    def desencolar(self) -> T:
        """Saca el dato de mayor prioridad. Urgentes primero, luego normales."""
        # O(1): revisa urgentes primero, luego normales
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()
        if not self._normales.esta_vacia():
            return self._normales.desencolar()
        raise IndexError("La cola de prioridad está vacía")

    def esta_vacia(self) -> bool:
        """Retorna True si no hay elementos en ninguna de las dos colas."""
        # O(1)
        return self._urgentes.esta_vacia() and self._normales.esta_vacia()

    def __len__(self) -> int:
        """Retorna el total de elementos en ambas colas."""
        # O(1)
        return len(self._urgentes) + len(self._normales)

    def __str__(self) -> str:
        """Muestra las dos colas como texto."""
        # O(n)
        return f"Urgentes: {self._urgentes}\nNormales: {self._normales}"
