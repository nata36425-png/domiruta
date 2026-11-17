from typing import Generic, Optional, TypeVar


from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Creamos la lista con el nodo simple iniciando desde la cabeza hasta la cola"""

    # O(1) Creamos la lista

    def __init__(self) -> None:
        """Creamos la lista vacia"""
        # O(1)
        self._cabeza: Optional[Nodo[T]] = None
        self._cola: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def insertar_inicio(self, dato: T) -> None:
        """Insertamos un dato al inicio de la lista"""
        # O(1): insertar al inicio
        nuevo = Nodo(dato)
        nuevo.siguiente = self._cabeza
        self._cabeza = nuevo
        if self._tamano == 0:
            self._cola = nuevo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Insertamos el dato al final de la lsita"""
        # O(1): Ya que requiere mntener la referencia a la cola
        nuevo = Nodo(dato)
        if self._tamano == 0:
            self._cabeza = nuevo
            self._cola = nuevo
        else:
            self._cola._siguiente = nuevo
            self._cola = nuevo
        self._tamano += 1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Validamos una posicion e insertamos el dato"""
        # O(n): Valida que la opcion exista
        if pos < 0 or pos > self._tamano:
            raise IndexError("Posición inválida")
        if pos == 0:
            self.insertar_inicio(dato)
        elif pos == self._tamano:
            self.insertar_final(dato)
        else:
            actual = self._cabeza
            for _ in range(pos - 1):
                actual = actual._siguiente
            nuevo = Nodo(dato)
            nuevo._siguiente = actual._siguiente
            actual._siguiente = nuevo
            self._tamano += 1

    def eliminar(self, dato: T) -> bool:
        """Elimina un dato que se requiera"""
        # O(n): Ya que elimina la primera coincidencia y en el peor de los casos recorre toda la lista
        if self._cabeza is None:
            return False
        if self._cabeza._dato == dato:
            self._cabeza = self._cabeza._siguiente
            if self._cabeza is None:
                self._cola = None
            self._tamano -= 1
            return True
        anterior = self._cabeza
        actual = self._cabeza._siguiente
        while actual is not None and actual._dato != dato:
            anterior = actual
            actual = actual._siguiente
        if actual is None:
            return False
        anterior._siguente = actual._siguiente
        if actual is self._cola:
            self._cola = anterior
        self._tamano -= 1
        return True

    def buscar(self, dato: T) -> int:
        """Buscamos un dato en la lista desde la cabeza y retornamos la posicion,
        si este no se encuentra al llegar a la cola se muestra -1"""
        # O(n) ya que en el peor caso, si no encuentra un dato recorrera toda la lista, nodo por nodo
        actual = self._cabeza
        posicion = 0

        while actual is not None:
            # Buscamos el dato si la lista no esta vacia y retornamos la posicion del dato

            if actual._dato == dato:
                return posicion
            actual = actual._siguiente
            posicion += 1
        return -1

    def obtener(self, pos: int) -> T:
        """Busca una posicion dada, si no esta lanza un error sin antes empezar a buscar,
        si esta buscara y devolvera el dato en la posicion buscada"""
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
