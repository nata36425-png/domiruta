import random
import time

from typing import Optional

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


def generar_clientes(
    lista: ListaEnlazada[Cliente], tabla: TablaHash[Cliente], cantidad: int
) -> None:
    """Generar clientes aleatorios y los almacena en ambas estructuras"""

    contador = 0

    while contador < cantidad:
        codigo = random.randint(1, 1000000)

        if tabla.buscar(codigo) is None:
            cliente = Cliente(codigo, f"Cliente {codigo}", "3001234567", "Centro")

            lista.insertar_final(cliente)
            tabla.insertar(codigo, cliente)

            contador += 1


def buscar_en_lista(lista: ListaEnlazada[Cliente], codigo: int) -> Optional[Cliente]:
    """Busca un cliente pro su codigo mediante una busqueda lineal"""
    # O(n) Ya que en el peor de los casos recorre todos los clientes

    actual = lista._cabeza

    while actual is not None:
        if actual._dato.codigo == codigo:
            return actual._dato

        actual = actual._siguiente

    return None


def generar_busquedas(
    clientes: ListaEnlazada[Cliente], cantidad: int
) -> ListaEnlazada[int]:
    """Genera codigos aleatorios de clientes existentes"""

    codigos = ListaEnlazada[int]()

    for _ in range(cantidad):
        posicion = random.randint(0, len(clientes) - 1)

        cliente = clientes.obtener(posicion)

        codigos.insertar_final(cliente.codigo)

    return codigos


def ejecutar_experimento() -> None:
    """Compara el tiempo de búsqueda de ambas estructuras."""

    random.seed(42)

    lista = ListaEnlazada[Cliente]()
    tabla = TablaHash[Cliente]()

    cantidad_clientes = 10000
    cantidad_busquedas = 1000

    print("Generando clientes...")

    generar_clientes(lista, tabla, cantidad_clientes)

    codigos = generar_busquedas(lista, cantidad_busquedas)

    # Medición de la lista enlazada.
    encontrados_lista = 0
    actual = codigos._cabeza

    inicio_lista = time.perf_counter()

    while actual is not None:
        if buscar_en_lista(lista, actual._dato) is not None:
            encontrados_lista += 1

        actual = actual._siguiente

    fin_lista = time.perf_counter()

    tiempo_lista = fin_lista - inicio_lista

    # Medición de la tabla hash.
    encontrados_hash = 0
    actual = codigos._cabeza

    inicio_hash = time.perf_counter()

    while actual is not None:
        if tabla.buscar(actual._dato) is not None:
            encontrados_hash += 1

        actual = actual._siguiente

    fin_hash = time.perf_counter()

    tiempo_hash = fin_hash - inicio_hash

    # Verificamos que ambas búsquedas sean correctas.
    assert encontrados_lista == cantidad_busquedas
    assert encontrados_hash == cantidad_busquedas

    # Presentamos los resultados.
    print("\n=== EXPERIMENTO DE RENDIMIENTO ===")

    print("Clientes registrados:", cantidad_clientes)
    print("Búsquedas realizadas:", cantidad_busquedas)

    print(f"Tiempo lista: {tiempo_lista:.6f} segundos")
    print(f"Tiempo hash: {tiempo_hash:.6f} segundos")

    print("Encontrados en lista:", encontrados_lista)
    print("Encontrados en hash:", encontrados_hash)

    print("Capacidad final del hash:", tabla._capacidad)
    print(f"Factor de carga: {tabla.factor_carga():.4f}")

    if tiempo_hash > 0:
        mejora = tiempo_lista / tiempo_hash
        print(f"Factor de aceleración: {mejora:.2f} veces")


if __name__ == "__main__":
    ejecutar_experimento()
