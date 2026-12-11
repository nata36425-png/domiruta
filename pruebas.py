from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from estructuras.cola import Cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from estructuras.arbol_bst import ArbolBST

from modelo.cliente import Cliente
from modelo.pedido import Pedido, EstadoPedido
from modelo.operacion import Operacion
from util.recursion import (
    sumar_valores,
    contar_urgentes,
    buscar_recursivo,
    invertir_lista,
)

from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos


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


def probar_tabla_hash():
    """Comprueba la inserción y manejo de colisiones"""

    tabla = TablaHash[str]()

    tabla.insertar(3, "Laura")
    tabla.insertar(14, "Daniel")
    tabla.insertar(25, "Ana")

    assert tabla._tamano == 3
    assert len(tabla._tabla[3]) == 3

    # Buscamos las claves existentes.
    assert tabla.buscar(3) == "Laura"
    assert tabla.buscar(14) == "Daniel"
    assert tabla.buscar(25) == "Ana"

    # Buscamos una clave inexistente en una posición ocupada.
    assert tabla.buscar(36) is None

    # Buscamos una clave en una posición vacía.
    assert tabla.buscar(7) is None

    # Actualizamos una clave existente.
    print("Antes:", tabla.buscar(14))

    tabla.insertar(14, "Carlos")

    print("Después:", tabla.buscar(14))

    assert tabla.buscar(14) == "Carlos"
    assert tabla._tamano == 3

    print("Todas las pruebas de inserción y búsqueda pasaron.")


def probar_eliminar_hash() -> None:
    """Comprueba la eliminación de entradas de la tabla hash."""

    tabla = TablaHash[str]()

    # Eliminar de una tabla vacía.
    assert tabla.eliminar(3) is False

    tabla.insertar(3, "Laura")
    tabla.insertar(14, "Daniel")
    tabla.insertar(25, "Ana")

    # Eliminar una entrada intermedia.
    assert tabla.eliminar(14) is True
    assert tabla.buscar(14) is None
    assert tabla._tamano == 2

    # Verificar que los demás elementos siguen existiendo.
    assert tabla.buscar(3) == "Laura"
    assert tabla.buscar(25) == "Ana"

    # Intentar eliminar una clave inexistente.
    assert tabla.eliminar(36) is False
    assert tabla._tamano == 2

    # Eliminar el primer elemento.
    assert tabla.eliminar(3) is True
    assert tabla._tamano == 1

    # Eliminar el último elemento.
    assert tabla.eliminar(25) is True
    assert tabla._tamano == 0
    assert tabla._tabla[3] is None

    # Comprobar que podemos reutilizar la posición.
    tabla.insertar(14, "Carlos")
    assert tabla.buscar(14) == "Carlos"
    assert tabla._tamano == 1

    print("Todas las pruebas de eliminación de TablaHash pasaron.")


def probar_factor_carga() -> None:
    """Comprueba el cálculo del factor de carga."""

    tabla = TablaHash[str]()

    # Tabla vacía.
    assert tabla.factor_carga() == 0.0

    # Insertamos tres elementos.
    tabla.insertar(3, "Laura")
    tabla.insertar(14, "Daniel")
    tabla.insertar(25, "Ana")

    assert tabla.factor_carga() == 3 / 11

    print("Factor de carga inicial:", tabla.factor_carga())

    # Actualizamos una clave existente.
    tabla.insertar(14, "Carlos")

    assert tabla.factor_carga() == 3 / 11

    # Eliminamos un elemento.
    tabla.eliminar(3)

    assert tabla.factor_carga() == 2 / 11

    print("Factor de carga después de eliminar:", tabla.factor_carga())

    print("Todas las pruebas de factor de carga pasaron.")


def probar_primos() -> None:
    """Comprueba los métodos auxiliares de números primos."""

    tabla = TablaHash[int]()

    # Números que no son primos.
    assert tabla._es_primo(-1) is False
    assert tabla._es_primo(0) is False
    assert tabla._es_primo(1) is False
    assert tabla._es_primo(22) is False
    assert tabla._es_primo(49) is False

    # Números primos.
    assert tabla._es_primo(2) is True
    assert tabla._es_primo(11) is True
    assert tabla._es_primo(23) is True
    assert tabla._es_primo(97) is True

    # Comprobamos las siguientes capacidades.
    assert tabla._siguiente_primo(22) == 23
    assert tabla._siguiente_primo(46) == 47
    assert tabla._siguiente_primo(94) == 97
    assert tabla._siguiente_primo(194) == 197

    # Si ya es primo, retorna el mismo número.
    assert tabla._siguiente_primo(23) == 23

    print("Todas las pruebas de números primos pasaron.")


def probar_redimensionamiento() -> None:
    """Comprueba el redimensionamiento y conservación de datos."""

    tabla = TablaHash[str]()

    assert tabla._capacidad == 11

    # Insertamos ocho elementos.
    for codigo in range(1, 9):
        tabla.insertar(codigo, f"Cliente {codigo}")

    assert tabla._tamano == 8
    assert tabla._capacidad == 11

    print("Capacidad inicial:", tabla._capacidad)
    print("Factor de carga:", tabla.factor_carga())

    # El noveno elemento activa el redimensionamiento.
    tabla.insertar(9, "Cliente 9")

    assert tabla._capacidad == 23
    assert tabla._tamano == 9

    print("Nueva capacidad:", tabla._capacidad)

    # Completamos los doce elementos.
    for codigo in range(10, 13):
        tabla.insertar(codigo, f"Cliente {codigo}")

    assert tabla._tamano == 12

    # Verificamos que ningún dato se haya perdido.
    for codigo in range(1, 13):
        assert tabla.buscar(codigo) == f"Cliente {codigo}"

    assert tabla.factor_carga() <= 0.75

    print("Elementos almacenados:", tabla._tamano)
    print("Factor de carga final:", tabla.factor_carga())

    print("Todas las pruebas de redimensionamiento pasaron.")


def probar_multiples_redimensionamientos() -> None:
    """Comprueba varios redimensionamientos consecutivos."""

    tabla = TablaHash[int]()

    for codigo in range(1, 101):
        tabla.insertar(codigo, codigo * 10)

    assert tabla._tamano == 100
    assert tabla._capacidad == 197

    for codigo in range(1, 101):
        assert tabla.buscar(codigo) == codigo * 10

    assert tabla.factor_carga() <= 0.75

    print("Capacidad final:", tabla._capacidad)
    print("Elementos almacenados:", tabla._tamano)
    print("Prueba de múltiples redimensionamientos correcta.")


def probar_cola() -> None:
    """Comprueba el funcionamiento FIFO de la cola."""

    cola = Cola[int]()

    # Comprobamos que inicialmente esté vacía.
    assert cola.esta_vacia() is True
    assert len(cola) == 0

    # Insertamos tres elementos.
    cola.encolar(10)
    cola.encolar(20)
    cola.encolar(30)

    assert len(cola) == 3
    assert cola.esta_vacia() is False

    print("Cola inicial:", cola)

    # Consultamos el frente sin eliminarlo.
    assert cola.frente() == 10
    assert len(cola) == 3

    # Comprobamos el principio FIFO.
    assert cola.desencolar() == 10
    assert cola.desencolar() == 20
    assert cola.desencolar() == 30

    # Verificamos que vuelva a estar vacía.
    assert cola.esta_vacia() is True
    assert len(cola) == 0
    assert cola._frente is None
    assert cola._fin is None

    # Desencolar una cola vacía.
    try:
        cola.desencolar()
    except IndexError:
        print("IndexError en desencolar controlado.")
    else:
        raise AssertionError("Se esperaba un IndexError.")

    # Consultar el frente de una cola vacía.
    try:
        cola.frente()
    except IndexError:
        print("IndexError en frente controlado.")
    else:
        raise AssertionError("Se esperaba un IndexError.")

    # Comprobamos que podamos reutilizarla.
    cola.encolar(40)

    assert cola.frente() == 40
    assert len(cola) == 1

    print("Todas las pruebas de Cola pasaron.")


def probar_cola_prioridad() -> None:
    """Comprueba la prioridad y el orden FIFO."""

    cola = ColaPrioridad[str]()

    assert cola.esta_vacia() is True
    assert len(cola) == 0

    # Insertamos pedidos normales y urgentes.
    cola.encolar("A", False)
    cola.encolar("B", True)
    cola.encolar("C", False)
    cola.encolar("D", True)

    assert len(cola) == 4

    print("Cola de prioridad inicial:")
    print(cola)

    # Los urgentes deben salir primero.
    assert cola.desencolar() == "B"
    assert cola.desencolar() == "D"

    # Después salen los normales.
    assert cola.desencolar() == "A"
    assert cola.desencolar() == "C"

    assert cola.esta_vacia() is True
    assert len(cola) == 0

    # Desencolar cuando está vacía.
    try:
        cola.desencolar()
    except IndexError:
        print("IndexError en cola de prioridad controlado.")
    else:
        raise AssertionError("Se esperaba un IndexError.")

    # Comprobamos que podamos reutilizarla.
    cola.encolar("E", False)
    cola.encolar("F", True)

    assert cola.desencolar() == "F"
    assert cola.desencolar() == "E"
    assert cola.esta_vacia() is True

    print("Todas las pruebas de ColaPrioridad pasaron.")


def probar_directorio_clientes() -> None:
    """Comprueba el funcionamiento del directorio de clientes."""

    directorio = DirectorioClientes()

    # Comprobamos que inicialmente esté vacío.
    assert directorio.cantidad_clientes() == 0
    assert directorio.buscar_cliente(101) is None

    cliente1 = Cliente(101, "Laura", "3001234567", "Chipre")
    cliente2 = Cliente(112, "Daniel", "3011234567", "Palermo")
    cliente3 = Cliente(101, "Ana", "3021234567", "Centro")
    cliente4 = Cliente(-1, "Carlos", "3031234567", "Centro")

    # Registro de clientes válidos.
    assert directorio.registrar_cliente(cliente1) is True
    assert directorio.registrar_cliente(cliente2) is True
    assert directorio.cantidad_clientes() == 2

    # Registro de un cliente duplicado.
    assert directorio.registrar_cliente(cliente3) is False
    assert directorio.cantidad_clientes() == 2

    # Registro con código inválido.
    assert directorio.registrar_cliente(cliente4) is False
    assert directorio.cantidad_clientes() == 2

    # Búsqueda de clientes existentes.
    assert directorio.buscar_cliente(101) is cliente1
    assert directorio.buscar_cliente(112) is cliente2

    # Búsqueda de un cliente inexistente.
    assert directorio.buscar_cliente(999) is None

    # Comprobamos que el cliente original no se sobrescribió.
    assert directorio.buscar_cliente(101).nombre == "Laura"

    print("Clientes registrados:", directorio.cantidad_clientes())
    print("Todas las pruebas de DirectorioClientes pasaron.")


def prueba_crear_pedido():
    """Comprueba la creación de pedidos."""

    gestor = GestorPedidos()

    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    pedido = gestor.crear_pedido(cliente, "Pizza", 25000, "Palermo", True)

    assert pedido.id == 1
    assert pedido.codigo_cliente == 101
    assert pedido.estado == EstadoPedido.EN_ESPERA
    assert pedido.urgente is True

    assert len(cliente.historial) == 1
    assert len(gestor._cola) == 1
    assert len(gestor._operaciones) == 1

    assert cliente.historial.obtener(0) is pedido

    print("Prueba crear pedido: correcta")


def prueba_ver_cola():
    """Comprueba la consulta de pedidos pendientes."""

    gestor = GestorPedidos()

    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    assert gestor.ver_cola() == "No hay pedidos en espera."
    print(repr(gestor.ver_cola()))

    pedido1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Palermo", False)

    pedido2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", True)

    resultado = gestor.ver_cola()

    assert isinstance(resultado, str)
    assert str(pedido1) in resultado
    assert str(pedido2) in resultado

    assert len(gestor._cola) == 2
    assert len(gestor._operaciones) == 2

    assert pedido1.estado == EstadoPedido.EN_ESPERA
    assert pedido2.estado == EstadoPedido.EN_ESPERA

    print("Prueba ver cola: correcta")


def prueba_retirar_pedido():
    """Comprueba que se pueda retirar un pedido conservando el orden."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)
    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", False)
    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", False)
    p4 = gestor.crear_pedido(cliente, "Pollo", 22000, "Centro", False)

    assert gestor.retirar_pedido(p3.id) is p3
    assert len(gestor._cola) == 3

    assert gestor.retirar_pedido(999) is None

    assert gestor._cola.desencolar() is p1
    assert gestor._cola.desencolar() is p2
    assert gestor._cola.desencolar() is p4

    assert gestor._cola.esta_vacia()

    print("Prueba retirar pedido: correcta")


def prueba_posicion_original():
    """Comprueba que se conserve la posición del pedido."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)
    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", False)
    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", False)
    p4 = gestor.crear_pedido(cliente, "Pollo", 22000, "Centro", False)

    operacion = Operacion("CANCELAR", p3, p3.estado)

    resultado = gestor.retirar_pedido(p3.id, operacion)

    assert resultado is p3
    assert operacion.posicion_anterior == 2
    assert len(gestor._cola) == 3

    assert gestor._cola.desencolar() is p1
    assert gestor._cola.desencolar() is p2
    assert gestor._cola.desencolar() is p4

    print("Prueba posición original: correcta")


def prueba_reinsertar_pedido():
    """Comprueba que un pedido recupere su posición original."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)
    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", False)
    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", False)
    p4 = gestor.crear_pedido(cliente, "Pollo", 22000, "Centro", False)

    operacion = Operacion("CANCELAR", p3, p3.estado)

    gestor.retirar_pedido(p3.id, operacion)

    assert len(gestor._cola) == 3
    assert operacion.posicion_anterior == 2

    gestor.reinsertar_pedido(p3, operacion.posicion_anterior)

    assert len(gestor._cola) == 4

    assert gestor._cola.desencolar() is p1
    assert gestor._cola.desencolar() is p2
    assert gestor._cola.desencolar() is p3
    assert gestor._cola.desencolar() is p4

    assert gestor._cola.esta_vacia()

    print("Prueba reinsertar pedido: correcta")


def prueba_cancelar_pedido():
    """Comprueba la cancelación de un pedido."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)

    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", False)

    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", False)

    # Cancelar el segundo pedido.
    assert gestor.cancelar_pedido(p2.id) is True

    # Verificar el estado.
    assert p2.estado == EstadoPedido.CANCELADO

    # Verificar la cantidad de pedidos pendientes.
    assert len(gestor._cola) == 2

    # El pedido permanece en el historial.
    assert len(cliente.historial) == 3
    assert cliente.historial.obtener(1) is p2

    # Verificar la operación almacenada.
    operacion = gestor._operaciones.cima()

    assert operacion.tipo == "CANCELAR"
    assert operacion.dato_afectado is p2
    assert operacion.estado_anterior == EstadoPedido.EN_ESPERA
    assert operacion.posicion_anterior == 1

    # Intentar cancelar un pedido inexistente.
    assert gestor.cancelar_pedido(999) is False

    # Intentar cancelar nuevamente el mismo pedido.
    assert gestor.cancelar_pedido(p2.id) is False

    # Las cancelaciones fallidas no generan operaciones.
    assert len(gestor._operaciones) == 4

    # Verificar que se conserva el orden.
    assert gestor._cola.desencolar() is p1
    assert gestor._cola.desencolar() is p3

    assert gestor._cola.esta_vacia()

    print("Prueba cancelar pedido: correcta")


def prueba_deshacer_creacion():
    """Comprueba que se pueda deshacer la creación de un pedido."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    assert gestor.deshacer() is False

    pedido = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)

    assert gestor.deshacer() is True

    assert gestor._cola.esta_vacia()
    assert cliente.historial.esta_vacia()
    assert gestor._operaciones.esta_vacia()

    assert gestor.deshacer() is False

    print("Prueba deshacer creación: correcta")


def prueba_deshacer_asignacion():
    """Comprueba que un pedido asignado recupere su posición."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)

    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", True)

    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", True)

    assert gestor.asignar_siguiente() is p2
    assert p2.estado == EstadoPedido.ASIGNADO

    assert gestor.deshacer() is True

    assert p2.estado == EstadoPedido.EN_ESPERA
    assert len(gestor._cola) == 3
    assert len(cliente.historial) == 3
    assert len(gestor._operaciones) == 3

    # Verificar prioridad y posición original.
    assert gestor.asignar_siguiente() is p2
    assert gestor.asignar_siguiente() is p3
    assert gestor.asignar_siguiente() is p1

    print("Prueba deshacer asignación: correcta")


def prueba_deshacer_cancelacion():
    """Comprueba que un pedido cancelado recupere su posición."""

    gestor = GestorPedidos()
    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    p1 = gestor.crear_pedido(cliente, "Pizza", 25000, "Centro", False)

    p2 = gestor.crear_pedido(cliente, "Pasta", 18000, "Centro", False)

    p3 = gestor.crear_pedido(cliente, "Arepa", 12000, "Centro", False)

    assert gestor.cancelar_pedido(p2.id) is True
    assert p2.estado == EstadoPedido.CANCELADO
    assert len(gestor._cola) == 2

    assert gestor.deshacer() is True

    assert p2.estado == EstadoPedido.EN_ESPERA
    assert len(gestor._cola) == 3
    assert len(cliente.historial) == 3
    assert len(gestor._operaciones) == 3

    # Verificar que se recuperó el orden original.
    assert gestor.asignar_siguiente() is p1
    assert gestor.asignar_siguiente() is p2
    assert gestor.asignar_siguiente() is p3

    print("Prueba deshacer cancelación: correcta")


def probar_insercion_bst() -> None:
    """Comprueba la inserción de elementos en el BST."""

    arbol = ArbolBST[int]()

    # Comprobar árbol vacío.
    assert arbol._raiz is None

    # Insertar elementos.
    assert arbol.insertar(50) is True
    assert arbol.insertar(30) is True
    assert arbol.insertar(70) is True
    assert arbol.insertar(20) is True
    assert arbol.insertar(40) is True
    assert arbol.insertar(60) is True
    assert arbol.insertar(80) is True

    # Comprobar la estructura.
    assert arbol._raiz._dato == 50
    assert arbol._raiz._izquierdo._dato == 30
    assert arbol._raiz._derecho._dato == 70

    assert arbol._raiz._izquierdo._izquierdo._dato == 20
    assert arbol._raiz._izquierdo._derecho._dato == 40

    assert arbol._raiz._derecho._izquierdo._dato == 60
    assert arbol._raiz._derecho._derecho._dato == 80

    # Comprobar que no acepta duplicados.
    assert arbol.insertar(50) is False
    assert arbol.insertar(30) is False

    print("Pruebas de inserción BST superadas.")


def probar_busqueda_bst() -> None:
    """Comprueba la búsqueda de elementos en el BST."""

    arbol = ArbolBST[int]()

    # Buscar en un árbol vacío.
    assert arbol.buscar(50) is None

    # Insertar elementos.
    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    # Buscar la raíz.
    assert arbol.buscar(50) == 50

    # Buscar en el subárbol izquierdo.
    assert arbol.buscar(20) == 20
    assert arbol.buscar(40) == 40

    # Buscar en el subárbol derecho.
    assert arbol.buscar(60) == 60
    assert arbol.buscar(80) == 80

    # Buscar datos inexistentes.
    assert arbol.buscar(35) is None
    assert arbol.buscar(100) is None

    print("Pruebas de busqueda BST superadas.")


def probar_minimo_maximo_bst() -> None:
    """Comprueba el mínimo y máximo del árbol BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    assert arbol.minimo() is None
    assert arbol.maximo() is None

    # Árbol con un solo nodo.
    arbol.insertar(50)

    assert arbol.minimo() == 50
    assert arbol.maximo() == 50

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    # Comprobar mínimo y máximo.
    assert arbol.minimo() == 20
    assert arbol.maximo() == 80

    # Eliminar el mínimo.
    assert arbol.eliminar(20) is True
    assert arbol.minimo() == 30

    # Eliminar el máximo.
    assert arbol.eliminar(80) is True
    assert arbol.maximo() == 70

    print("Pruebas de minimo y maximo BST superadas.")


def probar_eliminacion_bst() -> None:
    """Comprueba los tres casos de eliminación del BST."""

    arbol = ArbolBST[int]()

    # Eliminar en un árbol vacío.
    assert arbol.eliminar(50) is False

    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    # Caso 1: eliminar un nodo sin hijos.
    assert arbol.eliminar(20) is True
    assert arbol.buscar(20) is None
    assert arbol._raiz._izquierdo._izquierdo is None

    # Caso 2: eliminar un nodo con un hijo.
    assert arbol.eliminar(30) is True
    assert arbol.buscar(30) is None
    assert arbol._raiz._izquierdo._dato == 40

    # Caso 3: eliminar un nodo con dos hijos.
    assert arbol.eliminar(50) is True
    assert arbol.buscar(50) is None
    assert arbol._raiz._dato == 60

    # Comprobar que el sucesor original fue eliminado.
    assert arbol._raiz._derecho._izquierdo is None

    # Comprobar que los demás datos permanecen.
    assert arbol.buscar(40) == 40
    assert arbol.buscar(60) == 60
    assert arbol.buscar(70) == 70
    assert arbol.buscar(80) == 80

    # Eliminar un elemento inexistente.
    assert arbol.eliminar(999) is False

    # Eliminar los elementos restantes.
    assert arbol.eliminar(40) is True
    assert arbol.eliminar(60) is True
    assert arbol.eliminar(70) is True
    assert arbol.eliminar(80) is True

    # Comprobar que el árbol quedó vacío.
    assert arbol._raiz is None

    print("Pruebas de eliminacion BST superadas.")


def probar_altura_bst() -> None:
    """Comprueba el cálculo de la altura del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    assert arbol.altura() == -1

    # Árbol con un solo nodo.
    arbol.insertar(50)
    assert arbol.altura() == 0

    # Árbol con dos niveles.
    arbol.insertar(30)
    arbol.insertar(70)

    assert arbol.altura() == 1

    # Árbol con tres niveles.
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    assert arbol.altura() == 2

    # Aumentar la altura.
    arbol.insertar(10)

    assert arbol.altura() == 3

    # Comprobar la altura después de eliminar.
    arbol.eliminar(10)

    assert arbol.altura() == 2

    print("Pruebas de altura BST superadas.")


def probar_conteos_bst() -> None:
    """Comprueba el conteo de nodos y hojas del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    assert arbol.contar_nodos() == 0
    assert arbol.contar_hojas() == 0

    # Árbol con un solo nodo.
    arbol.insertar(50)

    assert arbol.contar_nodos() == 1
    assert arbol.contar_hojas() == 1

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    assert arbol.contar_nodos() == 7
    assert arbol.contar_hojas() == 4

    # Eliminar una hoja.
    arbol.eliminar(20)

    assert arbol.contar_nodos() == 6
    assert arbol.contar_hojas() == 3

    # Eliminar un nodo con un hijo.
    arbol.eliminar(30)

    assert arbol.contar_nodos() == 5
    assert arbol.contar_hojas() == 3

    # Intentar insertar un duplicado.
    assert arbol.insertar(50) is False
    assert arbol.contar_nodos() == 5

    print("Pruebas de conteo de nodos y hojas superadas.")


def probar_preorden_bst() -> None:
    """Comprueba el recorrido preorden del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    resultado = arbol.preorden()
    assert resultado.esta_vacia()

    # Árbol con un solo nodo.
    arbol.insertar(50)

    resultado = arbol.preorden()

    assert len(resultado) == 1
    assert resultado.obtener(0) == 50

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    resultado = arbol.preorden()

    # Comprobar la cantidad de elementos.
    assert len(resultado) == 7

    # Comprobar el orden del recorrido.
    assert resultado.obtener(0) == 50
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 20
    assert resultado.obtener(3) == 40
    assert resultado.obtener(4) == 70
    assert resultado.obtener(5) == 60
    assert resultado.obtener(6) == 80

    # Comprobar que el recorrido no modifica el árbol.
    assert arbol.contar_nodos() == 7
    assert arbol._raiz._dato == 50

    print("Pruebas de recorrido preorden superadas.")


def probar_inorden_bst() -> None:
    """Comprueba el recorrido inorden del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    resultado = arbol.inorden()
    assert resultado.esta_vacia()

    # Árbol con un solo nodo.
    arbol.insertar(50)

    resultado = arbol.inorden()

    assert len(resultado) == 1
    assert resultado.obtener(0) == 50

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    resultado = arbol.inorden()

    # Comprobar cantidad de elementos.
    assert len(resultado) == 7

    # Comprobar el orden ascendente.
    assert resultado.obtener(0) == 20
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 40
    assert resultado.obtener(3) == 50
    assert resultado.obtener(4) == 60
    assert resultado.obtener(5) == 70
    assert resultado.obtener(6) == 80

    # Comprobar el recorrido después de eliminar.
    assert arbol.eliminar(50) is True

    resultado = arbol.inorden()

    assert len(resultado) == 6

    assert resultado.obtener(0) == 20
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 40
    assert resultado.obtener(3) == 60
    assert resultado.obtener(4) == 70
    assert resultado.obtener(5) == 80

    print("Pruebas de recorrido inorden superadas.")


def probar_postorden_bst() -> None:
    """Comprueba el recorrido postorden del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    resultado = arbol.postorden()
    assert resultado.esta_vacia()

    # Árbol con un solo nodo.
    arbol.insertar(50)

    resultado = arbol.postorden()

    assert len(resultado) == 1
    assert resultado.obtener(0) == 50

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    resultado = arbol.postorden()

    # Comprobar cantidad de elementos.
    assert len(resultado) == 7

    # Comprobar el orden del recorrido.
    assert resultado.obtener(0) == 20
    assert resultado.obtener(1) == 40
    assert resultado.obtener(2) == 30
    assert resultado.obtener(3) == 60
    assert resultado.obtener(4) == 80
    assert resultado.obtener(5) == 70
    assert resultado.obtener(6) == 50

    # Comprobar que el árbol no fue modificado.
    assert arbol.contar_nodos() == 7
    assert arbol._raiz._dato == 50

    print("Pruebas de recorrido postorden superadas.")


def probar_por_niveles_bst() -> None:
    """Comprueba el recorrido por niveles del BST."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    resultado = arbol.por_niveles()
    assert resultado.esta_vacia()

    # Árbol con un solo nodo.
    arbol.insertar(50)

    resultado = arbol.por_niveles()

    assert len(resultado) == 1
    assert resultado.obtener(0) == 50

    # Insertar más elementos.
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    resultado = arbol.por_niveles()

    # Comprobar cantidad de elementos.
    assert len(resultado) == 7

    # Comprobar el orden del recorrido.
    assert resultado.obtener(0) == 50
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 70
    assert resultado.obtener(3) == 20
    assert resultado.obtener(4) == 40
    assert resultado.obtener(5) == 60
    assert resultado.obtener(6) == 80

    # Agregar un cuarto nivel.
    arbol.insertar(10)

    resultado = arbol.por_niveles()

    assert len(resultado) == 8
    assert resultado.obtener(7) == 10

    # Comprobar que no se modificó el árbol.
    assert arbol.contar_nodos() == 8
    assert arbol._raiz._dato == 50

    print("Pruebas de recorrido por niveles superadas.")


def probar_rango_bst() -> None:
    """Comprueba la búsqueda por rango con poda."""

    arbol = ArbolBST[int]()

    # Árbol vacío.
    assert arbol.buscar_rango(20, 60).esta_vacia()

    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    # Rango intermedio.
    resultado = arbol.buscar_rango(35, 65)

    assert len(resultado) == 3
    assert resultado.obtener(0) == 40
    assert resultado.obtener(1) == 50
    assert resultado.obtener(2) == 60

    # Comprobar que incluye ambos límites.
    resultado = arbol.buscar_rango(30, 70)

    assert len(resultado) == 5
    assert resultado.obtener(0) == 30
    assert resultado.obtener(4) == 70

    # Rango con todos los elementos.
    resultado = arbol.buscar_rango(0, 100)

    assert len(resultado) == 7

    # Rango sin resultados.
    assert arbol.buscar_rango(81, 100).esta_vacia()

    # Rango inválido.
    assert arbol.buscar_rango(80, 20).esta_vacia()

    # Límites iguales.
    resultado = arbol.buscar_rango(50, 50)

    assert len(resultado) == 1
    assert resultado.obtener(0) == 50

    # Comprobar que el árbol no fue modificado.
    assert arbol.contar_nodos() == 7

    print("Pruebas de busqueda por rango superadas.")


def probar_integracion_directorio_bst() -> None:
    """Comprueba la integración de la tabla hash y el BST."""

    directorio = DirectorioClientes()

    # Directorio vacío.
    assert directorio.cantidad_clientes() == 0
    assert directorio.listar_clientes_ordenados().esta_vacia()
    assert directorio.clientes_por_rango(100, 200).esta_vacia()

    # Crear clientes.
    cliente1 = Cliente(105, "Laura", "3001234567", "Centro")
    cliente2 = Cliente(102, "Daniel", "3101234567", "Palermo")
    cliente3 = Cliente(108, "Valentina", "3201234567", "Chipre")
    cliente4 = Cliente(101, "Camila", "3011234567", "Milan")
    cliente5 = Cliente(103, "Santiago", "3021234567", "Centro")

    # Registrar clientes.
    assert directorio.registrar_cliente(cliente1) is True
    assert directorio.registrar_cliente(cliente2) is True
    assert directorio.registrar_cliente(cliente3) is True
    assert directorio.registrar_cliente(cliente4) is True
    assert directorio.registrar_cliente(cliente5) is True

    # Comprobar cantidad en ambas estructuras.
    assert directorio.cantidad_clientes() == 5
    assert directorio._arbol.contar_nodos() == 5

    # Comprobar búsqueda por tabla hash.
    assert directorio.buscar_cliente(105) is cliente1
    assert directorio.buscar_cliente(102) is cliente2
    assert directorio.buscar_cliente(999) is None

    # Comprobar reporte ordenado.
    resultado = directorio.listar_clientes_ordenados()

    assert len(resultado) == 5

    assert resultado.obtener(0).codigo == 101
    assert resultado.obtener(1).codigo == 102
    assert resultado.obtener(2).codigo == 103
    assert resultado.obtener(3).codigo == 105
    assert resultado.obtener(4).codigo == 108

    # Comprobar búsqueda por rango.
    resultado = directorio.clientes_por_rango(102, 105)

    assert len(resultado) == 3
    assert resultado.obtener(0).codigo == 102
    assert resultado.obtener(1).codigo == 103
    assert resultado.obtener(2).codigo == 105

    # Verificar que ambas estructuras comparten el objeto.
    assert resultado.obtener(2) is cliente1
    assert resultado.obtener(2) is directorio.buscar_cliente(105)

    # Comprobar rango sin resultados.
    assert directorio.clientes_por_rango(200, 300).esta_vacia()

    # Comprobar rango inválido.
    assert directorio.clientes_por_rango(108, 101).esta_vacia()

    # Rechazar duplicados.
    duplicado = Cliente(105, "Otro", "123", "Centro")

    assert directorio.registrar_cliente(duplicado) is False

    # Rechazar códigos negativos.
    invalido = Cliente(-1, "Otro", "123", "Centro")

    assert directorio.registrar_cliente(invalido) is False

    # Verificar que ambas estructuras siguen sincronizadas.
    assert directorio.cantidad_clientes() == 5
    assert directorio._arbol.contar_nodos() == 5

    print("Pruebas de integracion DirectorioClientes y BST superadas.")


# ============================================
# PRUEBAS OBLIGATORIAS DEL PROYECTO DOMIRUTA
# ============================================


def prueba_obligatoria_1() -> None:
    """Comprueba la eliminacion en una lista vacia."""

    lista = ListaEnlazada[int]()

    assert lista.eliminar(10) is False
    assert lista.esta_vacia()
    assert len(lista) == 0

    print("[OK] Prueba 1: eliminarde una lista vacia.")


def prueba_obligatoria_2() -> None:
    """Comprueba la inversion recursiva de una lista."""

    lista = ListaEnlazada[int]()

    lista.insertar_final(1)
    lista.insertar_final(2)
    lista.insertar_final(3)
    lista.insertar_final(4)

    # Invertir recursivamnete los enlaces
    anterior_cabeza = lista._cabeza

    lista._cabeza = invertir_lista(lista._cabeza)
    lista._cola = anterior_cabeza

    # Comprobar el resultado

    assert len(lista) == 4

    assert lista.obtener(0) == 4
    assert lista.obtener(1) == 3
    assert lista.obtener(2) == 2
    assert lista.obtener(3) == 1

    assert lista._cabeza._dato == 4
    assert lista._cola._dato == 1
    assert lista._cola._siguiente is None

    print("[OK] Prueba 2: inversion recursiva.")
    print("     Resultado: 4 -> 3 -> 2 -> 1")


def prueba_obligatoria_3() -> None:
    """Comprueba la cancelación de un pedido y su recuperación."""

    gestor = GestorPedidos()

    cliente = Cliente(101, "Laura", "3001234567", "Centro")

    # Crear pedido.
    pedido = gestor.crear_pedido(cliente, "Pizza", 25000, "Palermo", False)

    assert pedido.estado == EstadoPedido.EN_ESPERA

    # Cancelar pedido.
    assert gestor.cancelar_pedido(pedido.id) is True
    assert pedido.estado == EstadoPedido.CANCELADO
    assert gestor._cola.esta_vacia()

    # Deshacer cancelación.
    assert gestor.deshacer() is True
    assert pedido.estado == EstadoPedido.EN_ESPERA

    # Comprobar que regresó a la cola.
    assert len(gestor._cola) == 1

    # Comprobar que permanece en el historial.
    assert len(cliente.historial) == 1
    assert cliente.historial.obtener(0) is pedido

    print("[OK] Prueba 3: crear, cancelar y deshacer.")
    print("     Estado final: EN_ESPERA")


def prueba_obligatoria_4() -> None:
    """Comprueba el funcionamiento de la cola de prioridad."""

    cola = ColaPrioridad[str]()

    cola.encolar("A", False)
    cola.encolar("B", True)
    cola.encolar("C", False)
    cola.encolar("D", True)

    assert len(cola) == 4

    # Desencolar respetando prioridad y orden FIFO.
    assert cola.desencolar() == "B"
    assert cola.desencolar() == "D"
    assert cola.desencolar() == "A"
    assert cola.desencolar() == "C"

    assert cola.esta_vacia()

    print("[OK] Prueba 4: cola de prioridad.")
    print("     Orden de salida: B, D, A, C")


def prueba_obligatoria_5() -> None:
    """Comprueba el manejo de colisiones de la tabla hash."""

    tabla = TablaHash[str](11)

    tabla.insertar(3, "Cliente A")
    tabla.insertar(14, "Cliente B")
    tabla.insertar(25, "Cliente C")

    # Comprobar la posición de las tres claves.
    assert tabla._hash(3) == 3
    assert tabla._hash(14) == 3
    assert tabla._hash(25) == 3

    # Comprobar que quedaron en la misma cubeta.
    cubeta = tabla._tabla[3]

    assert cubeta is not None
    assert len(cubeta) == 3

    # Comprobar las búsquedas.
    assert tabla.buscar(3) == "Cliente A"
    assert tabla.buscar(14) == "Cliente B"
    assert tabla.buscar(25) == "Cliente C"

    assert len(tabla) == 3

    print("[OK] Prueba 5: colisiones en tabla hash.")
    print("     Claves 3, 14 y 25 almacenadas en la posicion 3.")


def prueba_obligatoria_6() -> None:
    """Comprueba el redimensionamiento de la tabla hash."""

    tabla = TablaHash[int](11)

    capacidad_inicial = tabla._capacidad

    # Insertar 12 elementos.
    for codigo in range(1, 13):
        tabla.insertar(codigo, codigo * 10)

    # Comprobar que aumentó la capacidad.
    assert tabla._capacidad > capacidad_inicial

    # Comprobar que conserva los 12 elementos.
    assert len(tabla) == 12

    # Verificar que todos los datos se pueden recuperar.
    for codigo in range(1, 13):
        assert tabla.buscar(codigo) == codigo * 10

    assert tabla.factor_carga() <= 0.75

    print("[OK] Prueba 6: redimensionamiento de tabla hash.")
    print(f"     Capacidad inicial: {capacidad_inicial}")
    print(f"     Capacidad final: {tabla._capacidad}")
    print(f"     Elementos conservados: {len(tabla)}")


def prueba_obligatoria_7() -> None:
    """Comprueba la inserción y el recorrido inorden del BST."""

    arbol = ArbolBST[int]()

    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    resultado = arbol.inorden()

    assert len(resultado) == 7

    assert resultado.obtener(0) == 20
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 40
    assert resultado.obtener(3) == 50
    assert resultado.obtener(4) == 60
    assert resultado.obtener(5) == 70
    assert resultado.obtener(6) == 80

    print("[OK] Prueba 7: recorrido inorden del BST.")
    print("     Resultado: 20, 30, 40, 50, 60, 70, 80")


def prueba_obligatoria_8() -> None:
    """Comprueba la eliminación de la raíz con dos hijos."""

    arbol = ArbolBST[int]()

    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    # Eliminar la raíz.
    assert arbol.eliminar(50) is True

    # Comprobar que el dato eliminado ya no existe.
    assert arbol.buscar(50) is None

    # Comprobar la nueva raíz.
    assert arbol._raiz._dato == 60

    resultado = arbol.inorden()

    assert len(resultado) == 6

    assert resultado.obtener(0) == 20
    assert resultado.obtener(1) == 30
    assert resultado.obtener(2) == 40
    assert resultado.obtener(3) == 60
    assert resultado.obtener(4) == 70
    assert resultado.obtener(5) == 80

    print("[OK] Prueba 8: eliminacion de la raiz del BST.")
    print("     Resultado: 20, 30, 40, 60, 70, 80")


def ejecutar_pruebas_obligatorias() -> None:
    """Ejecuta los ocho casos exigidos en el documento."""

    print("\n============================================")
    print("     PRUEBAS OBLIGATORIAS DE DOMIRUTA")
    print("============================================\n")

    prueba_obligatoria_1()
    prueba_obligatoria_2()
    prueba_obligatoria_3()
    prueba_obligatoria_4()
    prueba_obligatoria_5()
    prueba_obligatoria_6()
    prueba_obligatoria_7()
    prueba_obligatoria_8()

    print("\n============================================")
    print("     8 DE 8 PRUEBAS OBLIGATORIAS SUPERADAS")
    print("============================================")


if __name__ == "__main__":
    probar_lista_enlazada()
    probar_cliente()
    probar_pedido()
    probar_operacion()
    probar_recursion()
    probar_pila()
    probar_tabla_hash()
    probar_eliminar_hash()
    probar_factor_carga()
    probar_primos()
    probar_redimensionamiento()
    probar_multiples_redimensionamientos()
    probar_cola()
    probar_cola_prioridad()
    probar_directorio_clientes()
    prueba_crear_pedido()
    prueba_ver_cola()
    prueba_retirar_pedido()
    prueba_posicion_original()
    prueba_reinsertar_pedido()
    prueba_cancelar_pedido()
    prueba_deshacer_creacion()
    prueba_deshacer_asignacion()
    prueba_deshacer_cancelacion()
    probar_insercion_bst()
    probar_busqueda_bst()
    probar_minimo_maximo_bst()
    probar_eliminacion_bst()
    probar_altura_bst()
    probar_conteos_bst()
    probar_preorden_bst()
    probar_inorden_bst()
    probar_postorden_bst()
    probar_por_niveles_bst()
    probar_rango_bst()
    probar_integracion_directorio_bst()
    ejecutar_pruebas_obligatorias()
