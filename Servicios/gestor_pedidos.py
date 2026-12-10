from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from servicios.gestor_pedidos import GestorPedidos


# Almacén temporal de clientes (luego será tabla hash)
clientes: ListaEnlazada = ListaEnlazada()
gestor: GestorPedidos = GestorPedidos()


def buscar_cliente(codigo: int) -> Cliente:
    """Busca un cliente por código. Retorna None si no existe."""
    # O(n): recorre nodo por nodo hasta encontrarlo
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato.codigo == codigo:
            return actual._dato
        actual = actual._siguiente
    return None


def pedir_entero(mensaje: str) -> int:
    """Pide un número entero y vuelve a preguntar si el usuario escribe otra cosa."""
    # O(1)
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debes escribir un número entero.")


def pedir_decimal(mensaje: str) -> float:
    """Pide un número decimal y vuelve a preguntar si el usuario escribe otra cosa."""
    # O(1)
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Debes escribir un número.")


def registrar_cliente() -> None:
    """Pide los datos por consola y agrega el cliente a la lista."""
    print("\n--- Registrar cliente ---")
    codigo = pedir_entero("Código: ")
    if buscar_cliente(codigo) is not None:
        print("Ya existe un cliente con ese código.")
        return
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    barrio = input("Barrio: ")
    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print(f"Cliente {nombre} registrado.")


def crear_pedido() -> None:
    """Crea un pedido usando el gestor."""
    print("\n--- Crear pedido ---")
    codigo = pedir_entero("Código del cliente: ")
    cliente = buscar_cliente(codigo)
    if cliente is None:
        print("Cliente no encontrado.")
        return
    descripcion = input("Descripción: ")
    valor = pedir_decimal("Valor: ")
    barrio_destino = input("Barrio destino: ")
    urgente = input("¿Es urgente? (s/n): ").lower() == "s"
    pedido = gestor.crear_pedido(cliente, descripcion, valor, barrio_destino, urgente)
    print(f"Pedido #{pedido.id} creado para {cliente.nombre}.")


def asignar_siguiente() -> None:
    """Asigna el siguiente pedido de la cola de prioridad."""
    print("\n--- Asignar siguiente pedido ---")
    pedido = gestor.asignar_siguiente()
    if pedido is None:
        print("No hay pedidos en espera.")
        return
    print("Pedido asignado:")
    print(pedido)


def ver_cola() -> None:
    """Muestra los pedidos que están en espera."""
    print("\n--- Cola de espera ---")
    print(gestor.ver_cola())


def ver_historial() -> None:
    """Muestra el historial de un cliente en orden normal y en reverso."""
    print("\n--- Ver historial ---")
    codigo = pedir_entero("Código del cliente: ")
    cliente = buscar_cliente(codigo)
    if cliente is None:
        print("Cliente no encontrado.")
        return
    if cliente.historial.esta_vacia():
        print("Este cliente no tiene pedidos.")
        return
    print("\nHistorial normal (más reciente primero):")
    print(cliente.historial)
    print("\nHistorial en reverso (más antiguo primero):")
    cliente.historial.imprimir_reversa()


def ver_total() -> None:
    """Muestra la suma total de los pedidos de un cliente."""
    print("\n--- Ver total ---")
    codigo = pedir_entero("Código del cliente: ")
    cliente = buscar_cliente(codigo)
    if cliente is None:
        print("Cliente no encontrado.")
        return
    total = 0.0
    actual = cliente.historial._cabeza
    while actual is not None:
        total += actual._dato.valor
        actual = actual._siguiente
    print(f"Total de pedidos de {cliente.nombre}: ${total:.2f}")


def main() -> None:
    """Menú principal del sistema DomiRuta."""
    while True:
        print("\n========== DOMIRUTA ==========")
        print("1. Registrar cliente")
        print("2. Crear pedido")
        print("3. Asignar siguiente pedido")
        print("4. Ver cola de espera")
        print("5. Ver historial de cliente")
        print("6. Ver total de pedidos")
        print("0. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            crear_pedido()
        elif opcion == "3":
            asignar_siguiente()
        elif opcion == "4":
            ver_cola()
        elif opcion == "5":
            ver_historial()
        elif opcion == "6":
            ver_total()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    main()