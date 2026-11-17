def sumar_valores(nodo) -> float:
    """Devuelve la suma de los valores de todos los pedidos desde este nodo."""
    # Tipo de recursión: lineal, porque después de la llamada todavía falta sumar.
    # Complejidad: tiempo O(n), espacio O(n) por las llamadas pendientes.
    if nodo is None:  # Caso base: nodo es None, ya no hay pedidos y la suma es 0.
        return 0
    return nodo._dato.valor + sumar_valores(
        nodo._siguiente
    )  # Caso recursivo: valor de este pedido + suma de los pedidos que siguen.


def contar_urgentes(nodo) -> int:
    """Devuelve la cantidad de pedidos urgentes que hay."""
    # Tipo de recursión: lineal, porque ya no queda nada si no se llama el caso recursivo
    # Complejidad: Tiempo O(n), espacio O(n) ya que registra y cuenta si hay pedidos urgentes, va sumando el numero de urgentes.

    if (
        nodo is None
    ):  # Caso base: Si el nodo es None, no hay pedidos urgentes y retorna 0 pedidos urgentes.
        return 0
    if nodo._dato.urgente:
        return 1 + contar_urgentes(nodo._siguiente)
    return contar_urgentes(
        nodo._siguiente
    )  # Caso recursivo: datos del pedido, si es urgente suma 1 y si no suma 0.


def buscar_recursivo(nodo, dato) -> bool:
    """Devuelve el dato que se busco de la lista"""
    # Tiempo de recursión: De cola ya que no queda nada pendiente y solo queda la recursion.
    # Complejidad: tiempo O(n), espacio O(n) ya que en el peor de los casos debe recorrer toda la lista si esta al final o no esta.

    if (
        nodo is None
    ):  # Caso base: Si el nodo es None no hay un dato en la lista que buscar y retorna Flase es decir que el dato no estas.
        return False
    if (
        nodo._dato == dato
    ):  # Caso base 2: Si el dato buscado es igual al dato de la lsita retorna True el dato si esta.
        return True
    return buscar_recursivo(
        nodo._siguiente, dato
    )  # Caso recursivo: Pregunta al nodo siguiente si el dato es el buscado y lo compara.


def imprimir_reversa_recursivo(nodo) -> None:
    """imprime una lista simple al revés sin usar la lista doble."""
    # Tipo de recursión: Lineal ya que hace falta el print luego de llamar la función recursiva
    # Complejidad: Tiempo O(n), espacio O(n) ya que tiene llamadas pendientes y se debe esperar a que se muestren los ultimos para seguir al otro nodo
    if (
        nodo is None
    ):  # Caso base: Si el nodo es None, no imprime nada ya que no hay lista por imrpimir al reves
        return
    imprimir_reversa_recursivo(
        nodo._siguiente
    )  # Caso recursivo: Muestra el nodo siguiente primero antes del dato en el que esta parado
    print(nodo._dato)


def invertir_lista(nodo):
    """invierte físicamente la lista simple y devuelve la nueva cabeza"""
    # Tipo de recursion: Lineal ya que despues de hacer la llamada de la función quedan pendientes 2 asignaciones
    # Complejidad: Tiempo O(n), espacio O(n), Ya que recorre la lista y toiene llamadas pendientes en cada nodo.
    if (
        nodo is None or nodo._siguiente is None
    ):  # Caso base: Si el nodo es None o uno de los nodos esta vacio la lista ya esta invertida.
        return nodo
    nueva_cabeza = invertir_lista(
        nodo._siguiente
    )  # Caso recursivo: Invierte los nodos y toma el siguiente o el asignado y lo pone en la cabeza
    nodo._siguiente._siguiente = nodo
    nodo._siguiente = None
    return nueva_cabeza
