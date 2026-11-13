from estructuras.lista_enlazada import ListaEnlazada
from Modelo.cliente import Cliente
from Modelo.Pedido import Pedido
from Util.recursion import sumar_valores
from typing import Generic, Optional, T


def buscar_cliente(clientes: ListaEnlazada, codigo: int) -> Optional[Cliente]:
    """Devuelve el cliente que tiene ese código o None si no existe el cliente buscado"""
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
        codigo = int(input("Código: "))
    except ValueError:
        print("Código invalido, vuelva a ingresar el código con números")
        return
    if buscar_cliente(clientes, codigo) is not None:
        print("Ya existe este cliente")
        return

    nombre = input("Nombre: ").strip()
    telefono = input("Teléfono: ").strip()
    barrio = input("Barrio: ").strip()

    if not nombre or not telefono or not barrio:
        print("Datos incompletos, ingreselos")
        return

    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print(f"Cliente{nombre} registrado con código {codigo}.")
