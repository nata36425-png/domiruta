from typing import Generic, Optional, TypeVar
from estructuras.lista_enlazada import ListaEnlazada

T = TypeVar("T")


class Entrada(Generic[T]):
    """Representa la entrada a la tabla con una clave y valor"""

    def __init__(self, clave: int, valor: T) -> None:
        """Inicia la clave y vcalor de la entrada"""
        # O(1) Ya que se asignan los atributos directamnete

        self.clave = clave
        self.valor = valor


class TablaHash(Generic[T]):

    def __init__(self, capacidad: int = 11) -> None:
        """Creamos nuestra tabla de capacidad 11"""
        # O(1) Ya que inicia el arreglo con tamaño fijo con 11 posiciones

        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")

        self._capacidad = capacidad
        self._tabla = [None] * capacidad
        self._tamano = 0

    def _hash(self, clave: int) -> int:
        """Calcula la posición correspondiente a una clave"""
        # O(1) Ya que realiza una operación

        return clave % self._capacidad

    def insertar(self, clave: int, valor: T) -> None:
        """Inserta un valor o actualizarlo si la clave existe"""
        # O(1) ya que solo se inserta y con redimensionamiento ella misma crece

        indice = self._hash(clave)

        if self._tabla[indice] is None:
            self._tabla[indice] = ListaEnlazada()

        lista = self._tabla[indice]
        actual = lista._cabeza

        while actual is not None:
            if actual._dato.clave == clave:

                actual._dato.valor = valor
                return

            actual = actual._siguiente

        entrada = Entrada(clave, valor)
        lista.insertar_final(entrada)

        self._tamano += 1

        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self, clave: int) -> Optional[T]:
        """Retrona el valor asociado a una clave o None si no existe"""
        # O(1) Ya que busca directamente la clave en la posición que se da

        indice = self._hash(clave)
        lista = self._tabla[indice]

        if lista is None:
            return None

        actual = lista._cabeza

        while actual is not None:
            if actual._dato.clave == clave:
                return actual._dato.valor

            actual = actual._siguiente

        return None

    def eliminar(self, clave: int) -> bool:
        
        """Elimina un dato de la tabla"""
        # O(1)

        indice = self._hash(clave)
        lista = self._tabla[indice]

        if lista is None:
            return False

        actual = lista._cabeza

        while actual is not None:
            if actual._dato.clave == clave:
                lista.eliminar(actual._dato)
                self._tamano -= 1

                if lista.esta_vacia():
                    self._tabla[indice] = None

                return True

            actual = actual._siguiente

        return False

    def factor_carga(self) -> float:
        """Retorna el factor de craga de la tabla hash"""
        # O(1) Ya que realiza una operación

        return self._tamano / self._capacidad

    def _es_primo(self, numero: int) -> bool:
        """Mira si un numero es primo o no"""
        # On (1) Ya que mira el numero e indica si es primo o no
        if numero < 2:
            return False

        divisor = 2

        while divisor * divisor <= numero:
            if numero % divisor == 0:
                return False

            divisor += 1

        return True

    def _siguiente_primo(self, numero: int) -> int:
        """Encuentra el numero primo mayor o igual al numero recibido"""
        # O(n)  Ya que busca el numero primo que sigue
        while not self._es_primo(numero):
            numero += 1

        return numero

    def _redimensionar(self) -> None:
        """Amplia la capacidad y reubica las entradas de la tabla"""
        # O(n) Ya que debe ordenar de nuevo cada elemento

        tabla_anterior = self._tabla

        self._capacidad = self._siguiente_primo(self._capacidad * 2)

        self._tabla = [None] * self._capacidad
        self._tamano = 0

        for lista in tabla_anterior:
            if lista is not None:
                actual = lista._cabeza

                while actual is not None:
                    self.insertar(actual._dato.clave, actual._dato.valor)

                    actual = actual._siguiente

    def __len__(self) -> int:
        """Retorna la cantidad de elementos almacenados"""
        # O(1) retorna directamente el tamaño sin recorridos

        return self._tamano
