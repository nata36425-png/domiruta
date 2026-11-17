from estructuras.lista_enlazada import ListaEnlazada
from Modelo.cliente import Cliente
from Modelo.Pedido import Pedido
from Util.recursion import sumar_valores
from typing import Generic, Optional, T


def buscar_cliente(clientes: ListaEnlazada, codigo: int) -> Optional[Cliente]:
    """Devuelve el cliente que tiene ese codigo o None si no existe el cliente buscado"""
    # O(n): Ya que en el peor de los casos recorre todos los clientes
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato.codigo == codigo:
            return actual._dato
        actual = actual._siguiente
    return None


def registrar_cliente(clientes: ListaEnlazada) -> None:
    """Pide los datos del cliente nuevo para agragarlo"""
    # 0(n): Ya que llama a biscar_cliengte en el peor de los casos recorre todos los clientes
    try:
        codigo = int(input("Codigo: "))
    except ValueError:
        print("Codigo invalido, vuelva a ingresar el codigo con numeros")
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


def mostrar_menu() -> int:
    """Devuelve el cliente, su pedido y las demas opciones que hay en el main"""
    # O(1): Muestra unos datos fijos
    print("\n=== DomiRuta ===")
    print("1. Registrar cliente")
    print("2. crear pedido")
    print("3. ver historial")
    print("4. Ver total")
    print("5. Salir")

    try:
        return int(input("Elija una opción: "))
    except ValueError:
        return 0


def main() -> None:
    """"""
    """Muestra el menu en un ciclo y atiende cada opcion hasta que se elige salir."""
    # O(n): Ya que recorre todas los metodos definidos
    clientes = ListaEnlazada()
    siguiente_id = 1

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            registrar_cliente(clientes)

        elif opcion == 2:
            print("Funcionalidad pendiente. ")

        elif opcion == 3:
            print("Funcionalidad pendiente")

        elif opcion == 4:
            print("Funcionalidad pendiente")

        elif opcion == 5:
            break

        else:
            print("Opcion invalida")

    print("Hasta pronto. ")


if __name__ == "__main__":
    main()
