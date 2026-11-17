from typing import Generic, Optional, TypeVar

from estructuras.nodo import NodoDoble

T = TypeVar("T")


class ListaDoble(Generic[T]):
    """Creamos la lista doble con sus atributos"""

    # O(1): Ya que creamos la lista doble vacia
    def __init__(self) -> None:
        """Empezamos con la lista vacia"""
        # O(1)
        self._cabeza: Optional[NodoDoble[T]] = None
        self._cola: Optional[NodoDoble[T]] = None
        self._tamano: int = 0

    def insertar_inicio(self, dato: T) -> None:
        """Agrega un dato al inicio de la lista."""
        # O(1): solo cambia la cabeza y su vecino inmediato.
        nuevo = NodoDoble(dato)
        nuevo._siguiente = self._cabeza
        if self._cabeza is not None:
            self._cabeza._anterior = nuevo
        else:
            self._cola = nuevo
        self._cabeza = nuevo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Agrega un dato al final de la lista."""
        # O(1): usa la referencia a la cola, sin recorrer nada.
        nuevo = NodoDoble(dato)
        nuevo._anterior = self._cola
        if self._cola is not None:
            self._cola._siguiente = nuevo
        else:
            self._cabeza = nuevo
        self._cola = nuevo
        self._tamano += 1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Inserta un dato en la posición dada; lanza IndexError si no es válida."""
        # O(n): en el caso del medio hay que avanzar hasta la posición.
        if pos < 0 or pos > self._tamano:
            raise IndexError("Posición inválida")
        if pos == 0:
            self.insertar_inicio(dato)
        elif pos == self._tamano:
            self.insertar_final(dato)
        else:
            anterior = self._cabeza
            for _ in range(pos - 1):
                anterior = anterior._siguiente

            siguiente = anterior._siguiente
            nuevo = NodoDoble(dato)
            nuevo._anterior = anterior
            nuevo._siguiente = siguiente
            anterior._siguiente = nuevo
            siguiente._anterior = nuevo
            self._tamano += 1

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera coincidencia del dato; devuelve True si lo eliminó."""
        # O(n): en el peor caso recorre toda la lista buscando el dato.
        actual = self._cabeza
        while actual is not None and actual._dato != dato:
            actual = actual._siguiente
        if actual is None:
            return False
        if actual._anterior is not None:
            actual._anterior._siguiente = actual._siguiente
        else:
            self._cabeza = actual._siguiente
        if actual._siguiente is not None:
            actual._siguiente._anterior = actual._anterior
        else:
            self._cola = actual._anterior
        self._tamano -= 1
        return True

    def buscar(self, dato: T) -> int:
        """Buscamos un dato en la lista desde la cabeza hasta la cola y retornamos -1 si no encontramos el dato buscado"""
        # O(n) ya que en el peor caso, si no encuentra un dato recorrera toda la lista, nodo por nodo
        actual = self._cabeza
        posicion = 0
        while actual is not None:
            if actual._dato == dato:
                return posicion
            actual = actual._siguiente
            posicion += 1
        return -1

    def obtener(self, pos: int) -> T:
        """Buscamos un dato en una posicion dada, si la posicion es invalida devuelve un error sin antes recorrer la lista
        si esta devolvera el dato de la posicion dada"""
        # O(n) ya que entre más alejada sea la posicion, más recorrido hara el for y dara n pasos

        if pos < 0 or pos >= self._tamano:
            raise IndexError("Posición fuera de rango")
        actual = self._cabeza
        for _ in range(pos):
            actual = actual._siguiente
        return actual._dato

    def __len__(self) -> int:
        """Nos devuelve la cantidad de nodos que tenemos en la lista"""
        # O(1) Ya que lee los nodos que hay y retorna la cantidad que tengamos
        return self._tamano

    def esta_vacia(self) -> bool:
        """Mira si la lista tiene datos o esta vacia y retorna True o False"""
        # O(1) Solo mira si hay datos para poder decir si esta vacia o no
        return self._cabeza is None

    def __str__(self) -> str:
        "Mostramos la lista como un texto"
        # O(n) Debe recorrer cada nodo para obtener el texto y los atributos que este va a llevar
        if self.esta_vacia():
            return "[]"

        texto = ""
        actual = self._cabeza
        while actual is not None:
            if texto:
                texto += " -> "
            texto += str(actual._dato)
            actual = actual._siguiente
        return texto

    def imprimir_reversa(self) -> None:
        """Muestra los nodos desde el ultimo que se creo hasta el primer nodo creado"""
        # O(n) Ya que voltea toda la lista recorriendo desde el ultimo hasta el nodo inicial
        if self.esta_vacia():
            print("[]")
            return
        texto = ""
        actual = self._cola
        while actual is not None:
            if texto:
                texto += " -> "
            texto += str(actual._dato)
            actual = actual._anterior
        print(texto)
