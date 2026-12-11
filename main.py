from typing import Optional
from math import isfinite

from modelo.cliente import Cliente
from estructuras.lista_enlazada import ListaEnlazada
from util.recursion import sumar_valores, contar_urgentes
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos


def buscar_cliente(directorio: DirectorioClientes, codigo: int) -> Optional[Cliente]:
    """Devuelve el cliente que tiene ese codigo o None si no existe el cliente buscado"""
    # O(1): Ya que busca directamente la psoción del codigo

    return directorio.buscar_cliente(codigo)


def registrar_cliente(directorio: DirectorioClientes) -> None:
    """Pide los datos del cliente nuevo para agragarlo"""
    # O(1): esperado con la tabla hash
    try:
        codigo = int(input("Codigo: "))
    except ValueError:
        print("Codigo invalido, vuelva a ingresar el codigo con numeros")
        return

    if codigo <= 0:
        print("El código debe ser mayor que cero")
        return

    if buscar_cliente(directorio, codigo) is not None:
        print("Ya existe este cliente")
        return

    nombre = input("Nombre: ").strip()
    telefono = input("Telefono: ").strip()
    barrio = input("Barrio: ").strip()

    if not nombre or not telefono or not barrio:
        print("Datos incompletos, ingreselos")
        return

    cliente = Cliente(codigo, nombre, telefono, barrio)

    if directorio.registrar_cliente(cliente):
        print(f"Cliente {nombre} registrado con codigo {codigo}")
    else:
        print("No se púdo registrar el cliente")


def crear_pedido(directorio: DirectorioClientes, gestor: GestorPedidos) -> None:
    """Crea un pedido y lo agrega al historial del cliente"""
    # O (1): Esperado al ingresar el codigo

    print("\n--- Crear pedido ---")
    try:
        codigo = int(input("Código del cliente: "))
    except ValueError:
        print("Código invalido.")
        return

    cliente = directorio.buscar_cliente(codigo)

    if cliente is None:
        print("El cliente no existe")
        return

    descripcion = input("Descripcion del pedido: ").strip()
    barrio_destino = input("Barrio de destino: ").strip()

    if not descripcion or not barrio_destino:
        print("Datos incompletos")
        return
    try:
        valor = float(input("Valor del pedido: "))

    except ValueError:
        print("Valor invalido")
        return

    if not 0 < valor < float("inf"):
        print("El valor debe ser psoitivo y finito")
        return

    respuesta = input("¿Es urgente? (s/n): ").strip().lower()

    if respuesta != "s" and respuesta != "n":
        print("Respuesta invalida")
        return

    urgente = respuesta == "s"

    pedido = gestor.crear_pedido(cliente, descripcion, valor, barrio_destino, urgente)

    print(f"Pedido  #{pedido.id} registrado correctamente")


def asignar_siguiente(gestor: GestorPedidos) -> None:
    """Asigna el siguiente pedido pendiente"""

    pedido = gestor.asignar_siguiente()

    if pedido is None:
        print("No hay pedidos en espera.")
        return

    print("Pedido asignado correctamente")
    print(pedido)


def cancelar_pedido(gestor: GestorPedidos) -> None:
    """Solicita el codigo que identifica el pedido que se cancelara"""

    try:
        id_pedido = int(input("ID Del pedido: "))
    except ValueError:
        print("El ID debe ser valido.")
        return

    if gestor.cancelar_pedido(id_pedido):
        print(f"Pedido #{id_pedido} cancelado correctamente.")
    else:
        print("El pedido no existe o no esta en espera.")


def deshacer_operacion(gestor: GestorPedidos) -> None:
    """Deshacer la ultima operacion realizada"""

    if gestor.deshacer():
        print("Operacion deshecha correctamente.")
    else:
        print("No ha operaciones en lista o no fue posible deshacer.")


def ver_cola(gestor: GestorPedidos) -> None:
    """Muestra los pedidos pendientes"""

    print("\n--- Cola de espera ---")
    print(gestor.ver_cola())


def mostrar_historial(directorio: DirectorioClientes) -> None:
    """Muestra todos los pedidos registrados de un cliente"""
    # O(n): Busca el cliente y recorre todo el historial

    try:
        codigo = int(input("Código  del cliente: "))
    except ValueError:
        print("Codigo invalido.")
        return

    cliente = buscar_cliente(directorio, codigo)

    if cliente is None:
        print("El cliente no existe")
        return

    if cliente.historial.esta_vacia():
        print("El cliente no tiene  pedidos registrados")
        return

    print(f"\n=== Historial de {cliente.nombre} ===")

    actual = cliente.historial._cabeza

    while actual is not None:
        print(actual._dato)
        actual = actual._siguiente


def mostrar_total(directorio: DirectorioClientes) -> None:
    """Muestra el valor total de los pedidos de un cliente"""
    # O(n) ya que debe buscar el cliente y sus pedidos

    try:
        codigo = int(input("Ingrese el código del cliente: "))
    except ValueError:
        print("Código invalido")
        return
    cliente = buscar_cliente(directorio, codigo)

    if cliente is None:
        print("El cliente no existe")
        return
    total = sumar_valores(cliente.historial._cabeza)

    print(f"El total de pedidos de {cliente.nombre}: ${total:.2f}")


def mostrar_urgentes(directorio: DirectorioClientes) -> None:
    """Muestra la cantidad urgente de pedidos que tiene un cliente"""
    # O(n) Busca al cliente y sus pedidos urgentes

    try:
        codigo = int(input("Ingrese el código del cliente: "))
    except ValueError:
        print("Código invalido")
        return

    cliente = buscar_cliente(directorio, codigo)

    if cliente is None:
        print("El cliente no existe")
        return

    cantidad = contar_urgentes(cliente.historial._cabeza)

    print(f"Estos son los pedidios urgentes de {cliente.nombre}: {cantidad} ")


def consultar_cliente(directorio: DirectorioClientes) -> None:
    """Solicita un código y muestra la información del cliente."""
    # O(1) esperado y O(n) en el peor caso.

    try:
        codigo = int(input("Ingrese el código del cliente: "))
    except ValueError:
        print("Código invalido")
        return

    cliente = buscar_cliente(directorio, codigo)

    if cliente is None:
        print("El cliente no existe")
        return

    print("\n=== Información del cliente ===")
    print(cliente)


def mostrar_clientes(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra los clientes contenidos en una lista enlazada"""
    # O(n) Ya que depende de la cantidad de clientes

    if clientes.esta_vacia():
        print("No se encontraron clientes.")
        return

    actual = clientes._cabeza

    while actual is not None:
        print(actual._dato)
        actual = actual._siguiente

    print(f"\nTotal de clientes: {len(clientes)}")


def listar_clientes_ordenados(directorio: DirectorioClientes) -> None:
    """Muestra los clientes ordenados por codigo."""
    # O(n)
    print("\n--- Reporte de clientes ordenados ---")

    clientes = directorio.listar_clientes_ordenados()

    mostrar_clientes(clientes)


def consultar_clientes_por_rango(directorio: DirectorioClientes) -> None:
    """Muestra a los clientes dentro de un rango de codigos"""
    # O(n) en el peor de los casos

    print("\n--- Consulta de clientes por rango ---")

    try:
        inferior = int(input("Codigo minimo: "))
        superior = int(input("Codigo maximo: "))

    except ValueError:
        print("Los codigos deben ser numero enteros.")
        return

    if inferior <= 0 or superior <= 0:
        print("Los codigos deben ser mayores de cero.")
        return

    if inferior > superior:
        print("El coduigo minimo no puede superar al maximo.")
        return

    clientes = directorio.clientes_por_rango(inferior, superior)

    mostrar_clientes(clientes)


def mostrar_menu() -> int:
    """Devuelve el cliente, su pedido y las demas opciones que hay en el main"""
    # O(1): Muestra unos datos fijos

    print("\n==== DomiRuta ====")
    print("1. Registrar cliente")
    print("2. Buscar cliente")
    print("3. Crear pedido")
    print("4. Asignar siguiente pedido")
    print("5. Cancelar pedido")
    print("6. Deshacer la ultima operacion")
    print("7. Ver la cola de espera")
    print("8. Mostrar el historial")
    print("9. Mostrar el total de pedidos")
    print("10. Pedidos urgentes")
    print("11. Listar clientes ordenados")
    print("12. Consultar clientes por rango")
    print("13. Salir")

    try:
        return int(input("Elija una opción: "))

    except ValueError:
        return 0


def main() -> None:
    """Muestra el menu en un ciclo y atiende cada opcion hasta que se elige salir."""
    # O(n): Ya que recorre todas los metodos definidos

    directorio = DirectorioClientes()
    gestor = GestorPedidos()

    while True:

        opcion = mostrar_menu()

        if opcion == 1:
            registrar_cliente(directorio)

        elif opcion == 2:
            consultar_cliente(directorio)

        elif opcion == 3:
            crear_pedido(directorio, gestor)

        elif opcion == 4:
            asignar_siguiente(gestor)

        elif opcion == 5:
            cancelar_pedido(gestor)

        elif opcion == 6:
            deshacer_operacion(gestor)

        elif opcion == 7:
            ver_cola(gestor)

        elif opcion == 8:
            mostrar_historial(directorio)

        elif opcion == 9:
            mostrar_total(directorio)

        elif opcion == 10:
            mostrar_urgentes(directorio)

        elif opcion == 11:
            listar_clientes_ordenados(directorio)

        elif opcion == 12:
            consultar_clientes_por_rango(directorio)

        elif opcion == 13:
            break

        else:
            print("Opcion invalida")

    print("Hasta pronto. ")


if __name__ == "__main__":
    main()
