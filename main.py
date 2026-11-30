from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido
from util.recursion import sumar_valores, contar_urgentes
from typing import Optional


def buscar_cliente(clientes: ListaEnlazada[Cliente], codigo: int) -> Optional[Cliente]:
    """Devuelve el cliente que tiene ese codigo o None si no existe el cliente buscado"""
    # O(n): Ya que en el peor de los casos recorre todos los clientes
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato.codigo == codigo:
            return actual._dato

        actual = actual._siguiente
    return None


def registrar_cliente(clientes: ListaEnlazada[Cliente]) -> None:
    """Pide los datos del cliente nuevo para agragarlo"""
    # O(n): Busca en todos los clientes para evitar codigos repetidos
    try:
        codigo = int(input("Codigo: "))
    except ValueError:
        print("Codigo invalido, vuelva a ingresar el codigo con numeros")
        return

    if codigo <= 0:
        print("El código debe ser mayor que cero")
        return

    if buscar_cliente(clientes, codigo) is not None:
        print("Ya existe este cliente")
        return

    nombre = input("Nombre: ").strip()
    telefono = input("Telefono: ").strip()
    barrio = input("Barrio: ").strip()

    if not nombre or not telefono or not barrio:
        print("Datos incompletos, ingreselos")
        return

    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print(f"Cliente {nombre} registrado con codigo {codigo}.")


def crear_pedido(clientes: ListaEnlazada[Cliente], siguiente_id: int) -> int:
    """Crea un pedido y lo agrega al historial del cliente"""
    # O (n): Busca al cliente en la lista

    try:
        codigo = int(input("Código del cliente: "))
    except ValueError:
        print("Código invalido.")
        return siguiente_id

    cliente = buscar_cliente(clientes, codigo)

    if cliente is None:
        print("El cliente no existe")
        return siguiente_id
    descripcion = input("Descripcion del pedido: ").strip()
    barrio_destino = input("Barrio de destino: ").strip()

    if not descripcion or not barrio_destino:
        print("Datos incompletos")
        return siguiente_id
    try:
        valor = float(input("Valor del pedido: "))
    except ValueError:
        print("Valor invalido")
        return siguiente_id
    if not (0 < valor < float("inf")):
        print("El valor debe ser psoitivo y finito")
        return siguiente_id

    respuesta = input("¿Es urgente? (s/n): ").strip().lower()

    if respuesta != "s" and respuesta != "n":
        print("Respuesta invalida")
        return siguiente_id

    urgente = respuesta == "s"

    pedido = Pedido(siguiente_id, codigo, descripcion, valor, barrio_destino, urgente)

    cliente.historial.insertar_final(pedido)

    print("Pedido registrado correctamente")
    print(pedido)

    return siguiente_id + 1


def mostrar_historial(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra todos los pedidos registrados de un cliente"""
    # O(n): Busca el cliente y recorre todo el historial

    try:
        codigo = int(input("Código  del cliente: "))
    except ValueError:
        print("Codigo invalido.")
        return

    cliente = buscar_cliente(clientes, codigo)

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


def mostrar_total(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra el valor total de los pedidos de un cliente"""
    # O(n) ya que debe buscar el cliente y sus pedidos

    try:
        codigo = int(input("Ingrese el código del cliente: "))
    except ValueError:
        print("Código invalido")
        return
    cliente = buscar_cliente(clientes, codigo)

    if cliente is None:
        print("El cliente no existe")
        return
    total = sumar_valores(cliente.historial._cabeza)

    print(f"El total de pedidos de {cliente.nombre}: ${total:.2f}")


def mostrar_urgentes(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra la cantidad urgente de pedidos que tiene un cliente"""
    # O(n) Busca al cliente y sus pedidos urgentes

    try:
        codigo = int(input("Ingrese el código del cliente: "))
    except ValueError:
        print("Código invalido")
        return

    cliente = buscar_cliente(clientes, codigo)

    if cliente is None:
        print("El cliente no existe")
        return

    cantidad = contar_urgentes(cliente.historial._cabeza)

    print(f"Estos son los pedidios urgentes de {cliente.nombre}: {cantidad} ")


def mostrar_menu() -> int:
    """Devuelve el cliente, su pedido y las demas opciones que hay en el main"""
    # O(1): Muestra unos datos fijos
    print("\n=== DomiRuta ===")
    print("1. Registrar cliente")
    print("2. crear pedido")
    print("3. ver historial")
    print("4. Ver total")
    print("5. Mostrar pedidos urgentes")
    print("6. Salir")

    try:
        return int(input("Elija una opción: "))
    except ValueError:
        return 0


def main() -> None:
    """"""
    """Muestra el menu en un ciclo y atiende cada opcion hasta que se elige salir."""
    # O(n): Ya que recorre todas los metodos definidos
    clientes = ListaEnlazada[Cliente]()
    siguiente_id = 1

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            registrar_cliente(clientes)

        elif opcion == 2:
            siguiente_id = crear_pedido(clientes, siguiente_id)

        elif opcion == 3:
            mostrar_historial(clientes)

        elif opcion == 4:
            mostrar_total(clientes)

        elif opcion == 5:
            mostrar_urgentes(clientes)

        elif opcion == 6:
            break

        else:
            print("Opcion invalida")

    print("Hasta pronto. ")


if __name__ == "__main__":
    main()
