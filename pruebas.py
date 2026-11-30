from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido, EstadoPedido
from modelo.operacion import Operacion
from util.recursion import (
    sumar_valores,
    contar_urgentes,
    buscar_recursivo,
    invertir_lista,
)
from estructuras.pila import Pila


def probar_lista_enlazada():
    """Comprueba el funcionamiento de la lista simple."""

    lista = ListaEnlazada[int]()

    # Prueba de lista vacía
    assert lista.esta_vacia() is True
    assert lista.eliminar(10) is False

    # Prueba de inserciones
    lista.insertar_inicio(20)
    lista.insertar_inicio(10)
    lista.insertar_final(40)
    lista.insertar_en(2, 30)

    print("Lista inicial:", lista)

    assert len(lista) == 4
    assert lista.obtener(2) == 30
    assert lista.buscar(20) == 1
    assert lista.buscar(100) == -1

    # Prueba de eliminación intermedia
    assert lista.eliminar(20) is True
    assert lista.obtener(1) == 30
    assert len(lista) == 3

    print("Lista después de eliminar 20:", lista)

    # Prueba de eliminación de extremos
    assert lista.eliminar(10) is True
    assert lista.eliminar(40) is True
    assert len(lista) == 1

    # Prueba de eliminación del único nodo
    assert lista.eliminar(30) is True
    assert lista.esta_vacia() is True
    assert len(lista) == 0
    assert lista._cola is None

    print("Todas las pruebas de ListaEnlazada pasaron.")


def probar_cliente():
    """Comprueba la creación y comparación de clientes."""

    cliente1 = Cliente(101, "Laura", "3001234567", "Chipre")
    cliente2 = Cliente(205, "Daniel", "3011234567", "Palermo")
    cliente3 = Cliente(101, "Laura", "3001234567", "Chipre")

    # Verificamos los atributos
    assert cliente1.codigo == 101
    assert cliente1.nombre == "Laura"

    # Verificamos que el historial sea una lista simple vacía
    assert isinstance(cliente1.historial, ListaEnlazada)
    assert cliente1.historial.esta_vacia() is True

    # Verificamos las comparaciones
    assert cliente1 < cliente2
    assert cliente1 == cliente3
    assert cliente1 != cliente2

    print(cliente1)
    print("Todas las pruebas de Cliente pasaron.")


def probar_pedido():
    "Comprueba la creaciíon y estado de un pedido."

    pedido = Pedido(1, 101, "Hamburguesa", 25000.0, "Chipre", True)

    # Verificamos atributos
    assert pedido.id == 1
    assert pedido.codigo_cliente == 101
    assert pedido.valor == 25000.0
    assert pedido.urgente is True

    # Verificamos su estado inicial
    assert pedido.estado == EstadoPedido.EN_ESPERA

    # Verificamos un cambio de estado
    pedido.estado = EstadoPedido.ASIGNADO
    assert pedido.estado == EstadoPedido.ASIGNADO

    # Verificamos que el pedido se pueda agregar al historial
    cliente = Cliente(101, "Laura", "3001234567", "Chipre")
    cliente.historial.insertar_final(pedido)

    assert len(cliente.historial) == 1
    assert cliente.historial.obtener(0) is pedido

    print(pedido)
    print("Todas las pruebas de pedido pasaron")


def probar_operacion():
    "Comprueba el almacenamiento de una operación"

    pedido = Pedido(15, 101, "Pizza", 30000.0, "Chipre", False)

    # Creamos una operación sin estado anterior
    creacion = Operacion("CREAR", pedido)

    assert creacion.tipo == "CREAR"
    assert creacion.dato_afectado is pedido
    assert creacion.estado_anterior is None

    # Guardamos el estado antes de cancelar
    cancelacion = Operacion("CANCELAR", pedido, pedido.estado)

    pedido.estado = EstadoPedido.CANCELADO

    assert cancelacion.tipo == "CANCELAR"
    assert cancelacion.dato_afectado is pedido
    assert cancelacion.estado_anterior == EstadoPedido.EN_ESPERA
    assert pedido.estado == EstadoPedido.CANCELADO

    # Simulamos la restauracion del estado anterior
    pedido.estado = cancelacion.estado_anterior

    assert pedido.estado == EstadoPedido.EN_ESPERA

    print("Todoas las pruebas de Operacion pasaron.")


def probar_recursion():
    """Probamos las funciones recursivas"""

    cliente = Cliente(101, "Laura", "3001234567", "Chipre")

    pedido1 = Pedido(1, 101, "Pizza", 10000.0, "Chipre", True)
    pedido2 = Pedido(2, 101, "Hamburguesa", 20000.0, "Chipre", False)
    pedido3 = Pedido(3, 101, "Sushi", 30000.0, "Chipre", True)

    cliente.historial.insertar_final(pedido1)
    cliente.historial.insertar_final(pedido2)
    cliente.historial.insertar_final(pedido3)

    # Prueba de sumar valores
    total = sumar_valores(cliente.historial._cabeza)
    assert total == 60000.0
    print("Total de pedidos: ", total)

    # Contar urgentes prueba
    urgentes = contar_urgentes(cliente.historial._cabeza)
    assert urgentes == 2
    print("Pedidos urgentes: ", urgentes)

    # Prueba busqueda recursiva
    assert buscar_recursivo(cliente.historial._cabeza, pedido2) is True
    print("Busqueda recursiva correcta.")

    # Prueba de inversión
    lista = ListaEnlazada[int]()

    lista.insertar_final(1)
    lista.insertar_final(2)
    lista.insertar_final(3)
    lista.insertar_final(4)

    print("Lista original: ", lista)

    cabeza_anterior = lista._cabeza
    lista._cabeza = invertir_lista(lista._cabeza)
    lista._cola = cabeza_anterior

    assert lista.obtener(0) == 4
    assert lista.obtener(1) == 3
    assert lista.obtener(2) == 2
    assert lista.obtener(3) == 1
    assert len(lista) == 4

    print("Lista invertida: ", lista)

    # Verificamos que la nueva cola funcione
    lista.insertar_final(5)
    assert lista.obtener(4) == 5

    # Pruebas de caso base
    assert sumar_valores(None) == 0.0
    assert contar_urgentes(None) == 0
    assert buscar_recursivo(None, 10) is False
    assert invertir_lista(None) is None
    assert buscar_recursivo(lista._cabeza, 99) is False

    print("Todas las pruebas de recursión pasan")


def probar_pila():
    """Comp´rueba el funcionamiento de la pila"""

    pila = Pila[int]()

    # Prueba de pila vacia
    assert pila.esta_vacia() is True
    assert len(pila) == 0

    # Prueba de apilar
    pila.apilar(10)
    pila.apilar(20)
    pila.apilar(30)

    assert len(pila) == 3
    assert pila.esta_vacia() is False

    # Prueba de cima
    assert pila.cima() == 30
    assert len(pila) == 3

    # Prueba del principio LIFO
    assert pila.desapilar() == 30
    assert pila.desapilar() == 20
    assert pila.desapilar() == 10

    # Verificamos que vuelva a estar vacía
    assert pila.esta_vacia() is True
    assert len(pila) == 0

    # Prueba de desapilar una pila vacía
    try:
        pila.desapilar()
    except IndexError:
        print("IndexError controlado correctamente.")
    else:
        raise AssertionError("Se esperaba un IndexError.")

    # Prueba de consultar la cima vacía
    try:
        pila.cima()
    except IndexError:
        print("IndexError en cima controlado correctamente.")
    else:
        raise AssertionError("Se esperaba un IndexError.")

    # Verificamos que podamos reutilizar la pila
    pila.apilar(40)
    assert pila.cima() == 40
    assert len(pila) == 1

    print("Todas las pruebas de Pila pasaron.")


if __name__ == "__main__":
    probar_lista_enlazada()
    probar_cliente()
    probar_pedido()
    probar_operacion()
    probar_recursion()
    probar_pila()
