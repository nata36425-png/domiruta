from typing import Generic, Optional, TypeVar

from estructuras.nodo import NodoArbol
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.cola import Cola
T = TypeVar("T")


class ArbolBST(Generic[T]):
    """Implementamos el arbol binario"""

    def __init__(self) -> None:
        """Iniciamos el arbol vacio"""
        # O(1) Ya que solo asignamos

        self._raiz: Optional[NodoArbol[T]] = None

    def insertar(self, dato: T) -> bool:
        """Insertar un dato respetando el BST"""
        # O( log n) O(n) Ya que usa la altura del arbol

        if self._raiz is None:
            self._raiz = NodoArbol(dato)
            return True

        actual = self._raiz

        while actual is not None:

            if dato == actual._dato:
                return False

            elif dato < actual._dato:

                if actual._izquierdo is None:
                    actual._izquierdo = NodoArbol(dato)
                    return True

                actual = actual._izquierdo

            else:
                if actual._derecho is None:
                    actual._derecho = NodoArbol(dato)
                    return True

                actual = actual._derecho

        return False

    def buscar(self, dato: T) -> Optional[T]:
        """Busca un dato dentro del arbol"""
        # O(n) Ya que depende de la altura del arbol

        actual = self._raiz

        while actual is not None:

            if dato == actual._dato:
                return actual._dato

            elif dato < actual._dato:
                actual = actual._izquierdo

            else:
                actual = actual._derecho

        return None

    def _nodo_minimo(self, nodo: NodoArbol[T]) -> NodoArbol[T]:
        """Encuentra el nodo con el menor valor del subarbol"""
        # O(n) Depende de la altura del subarbol

        actual = nodo

        while actual._izquierdo is not None:
            actual = actual._izquierdo

        return actual

    def _eliminar_recursivo(
        self, nodo: Optional[NodoArbol[T]], dato: T
    ) -> Optional[NodoArbol[T]]:
        """Elimina un dato y retorna la nueva raiz del subarbol"""
        # O(n) Depende de la altura del arbol

        if nodo is None:
            return None

        if dato == nodo._dato:

            # Caso 1 y 2: sin hijos o con hijo derecho
            if nodo._izquierdo is None:
                return nodo._derecho

            # Caso 2: Solo tenemos el hijo izquierdo
            if nodo._derecho is None:
                return nodo._izquierdo

            # Caso 3: tiene dos hijos
            sucesor = self._nodo_minimo(nodo._derecho)

            nodo._dato = sucesor._dato

            nodo._derecho = self._eliminar_recursivo(nodo._derecho, sucesor._dato)

        elif dato < nodo._dato:

            nodo._izquierdo = self._eliminar_recursivo(nodo._izquierdo, dato)

        else:

            nodo._derecho = self._eliminar_recursivo(nodo._derecho, dato)

        return nodo

    def eliminar(self, dato: T) -> bool:
        """Elimina un dato del arbol"""
        # O(n) Ya que depende de la altura del arbol y en el peor de los casos

        if self.buscar(dato) is None:
            return False

        self._raiz = self._eliminar_recursivo(self._raiz, dato)

        return True

    def minimo(self) -> Optional[T]:
        """Retorna el dato menor que hay dentro del arbol"""
        # O(n) depende de la altura del arbol

        if self._raiz is None:
            return None

        return self._nodo_minimo(self._raiz)._dato

    def maximo(self) -> Optional[T]:
        """Retorna el dato mayor del arbol"""
        # O(n) Ya que depende de la altura del arbol

        if self._raiz is None:
            return None

        actual = self._raiz

        while actual._derecho is not None:
            actual = actual._derecho

        return actual._dato

    def altura(self) -> int:
        """Retornar la altura del arbol por aristas"""

        # O(n) Ya que depende de la cantidad de aristas

        return self._altura_recursiva(self._raiz)

    def _altura_recursiva(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Calcula recursivamente la altura de un subarbol"""
        # O(n) Depende de la cantidad de aristas

        if nodo is None:
            return -1

        altura_izquierda = self._altura_recursiva(nodo._izquierdo)

        altura_derecha = self._altura_recursiva(nodo._derecho)

        if altura_izquierda > altura_derecha:
            return 1 + altura_izquierda

        return 1 + altura_derecha

    def contar_nodos(self) -> int:
        """Retirna la cantidad de nodos del arbol"""
        # O(n) Ya que recorre todos los nodos del arbol

        return self._contar_nodos_recursivo(self._raiz)

    def _contar_nodos_recursivo(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Cuenta recursivamnete la cantidad de nodos del arbol"""
        # O(n) Ya que cuenta cada nodo del arbol

        if nodo is None:
            return 0

        izquierda = self._contar_nodos_recursivo(nodo._izquierdo)

        derecha = self._contar_nodos_recursivo(nodo._derecho)

        return 1 + izquierda + derecha

    def contar_hojas(self) -> int:
        """Retorna la canridad de hojas del arbol"""
        # O(n) Ya que debe recorrer cada nodo

        return self._contar_hojas_recursivo(self._raiz)

    def _contar_hojas_recursivo(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Cuenta recursivamente las hojas del subarbol"""
        # O(n) Ya que recorre todos los nodos

        if nodo is None:
            return 0

        if nodo._izquierdo is None and nodo._derecho is None:
            return 1

        izquierda = self._contar_hojas_recursivo(nodo._izquierdo)

        derecha = self._contar_hojas_recursivo(nodo._derecho)

        return izquierda + derecha

    def preorden(self) -> ListaEnlazada[T]:
        """Retorna los datos del arbol en preorden"""
        # O(n) Ya que debe recorrer los nodos en preorden
        
        resultado: ListaEnlazada[T] = ListaEnlazada()
        
        self._preorden_recursivo(self._raiz, resultado)
        
        return resultado
    
    def _preorden_recursivo(self, nodo: Optional[NodoArbol[T]], resultado: ListaEnlazada[T]) -> None:
        """Recorre de forma recursiva el arbol en preorden"""
        # O(n) Ya que recorre cada nodo en preorden
        
        if nodo is None:
            return
        
        resultado.insertar_final(nodo._dato)
        
        self._preorden_recursivo(nodo._izquierdo, resultado)
        
        self._preorden_recursivo(nodo._derecho, resultado)
    
    def inorden(self) -> ListaEnlazada[T]:
        """Retorna los datos del arbol en inorden"""
        # O(n)
        
        resultado : ListaEnlazada[T] = ListaEnlazada()
        
        self._inorden_recursivo(self._raiz, resultado)
        
        return resultado
    
    def _inorden_recursivo(self, nodo: Optional[NodoArbol[T]], resultado: ListaEnlazada[T]) -> None:
        """Recorre el arbol de forma recursiva en inorden"""    
        # O(n) Ya que debe visitar todos los nodos
        
        if nodo is None:
            return
        
        self._inorden_recursivo(nodo._izquierdo, resultado)
        
        resultado.insertar_final(nodo._dato)
        
        self._inorden_recursivo(nodo._derecho, resultado)
        
    def postorden(self) -> ListaEnlazada[T]:
        """Retorna los datos del arbol en postorden"""
        # O(n) Ya que visita todos los nodos
        
        resultado: ListaEnlazada[T] = ListaEnlazada()
        
        self._postorden_recursivo(self._raiz, resultado)
        
        return resultado
    
    def _postorden_recursivo(self, nodo: Optional[NodoArbol[T]], resultado: ListaEnlazada[T]) -> None:
        """Recorre de forma recursiva el arbol en postorden"""
        # O(n) Ya que visita todos los nodos
        
        if nodo is None:
            return
        
        self._postorden_recursivo(nodo._izquierdo, resultado)
        
        self._postorden_recursivo(nodo._derecho, resultado)
        
        resultado.insertar_final(nodo._dato)
    
    def por_niveles(self) -> ListaEnlazada[T]:
        """Recorre el arbol por niveles utilizando la cola"""
        # O (n) Ya que cada nodo se encola y desencola y se almacena una sola vez
        
        resultado : ListaEnlazada[T] = ListaEnlazada()
        
        if self._raiz is None:
            return resultado
        
        cola: Cola[NodoArbol[T]] = Cola()
        
        cola.encolar(self._raiz)
        
        while not cola.esta_vacia():
            
            actual = cola.desencolar()
            
            resultado.insertar_final(actual._dato)
            
            if actual._izquierdo is not None:
                cola.encolar(actual._izquierdo)
            
            if actual._derecho is not None:
                cola.encolar(actual._derecho)
            
        return resultado
    
    def buscar_rango(self, inferior: T, superior: T) -> ListaEnlazada[T]:
        """Retorna los datos dentro de un rango propuesto"""
        # O (n) en el peor de los casos
        
        resultado: ListaEnlazada[T] = ListaEnlazada()
        
        if superior < inferior:
            return resultado
        
        self._rango_recursivo(self._raiz, inferior, superior, resultado)
        
        return resultado
    
    def _rango_recursivo(self, nodo: Optional[NodoArbol[T]], inferior: T, superior: T, resultado: ListaEnlazada[T]) -> None:
        """Busca recursivamente datos dentro del ranfo establecido con poda"""
        # O(n) En el peor de los casos
        
        if nodo is None:
            return
        
        if inferior < nodo._dato:
            self._rango_recursivo(nodo._izquierdo, inferior, superior, resultado)
            
        if not (nodo._dato < inferior) and not (superior < nodo._dato):
            resultado.insertar_final(nodo._dato)
            
        if nodo._dato < superior:
            self._rango_recursivo(nodo._derecho, inferior, superior, resultado)
            
    