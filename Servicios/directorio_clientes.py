from typing import Optional
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class DirectorioClientes:
    """Gestiona el registro y busqueda de los clientes"""

    def __init__(self) -> None:
        """Creamos un directorio de clientes vacio"""
        # O(1) Iniciamos una tabla hash de capacidad fija

        self._clientes: TablaHash[Cliente] = TablaHash()

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente si su codigo es valido y no existe"""
        # O(1) Sin contar la busqueda del codigo y solo registramos al cliente

        if cliente.codigo <= 0:
            return False

        if self._clientes.buscar(cliente.codigo) is not None:
            return False

        self._clientes.insertar(cliente.codigo, cliente)

        return True

    def buscar_cliente(self, codigo: int) -> Optional[Cliente]:
        """Busca el cliente por codigo y retorna None si no existe"""
        # O(n) Ya que en el peor de los casos debe buscar a todos los clientes

        return self._clientes.buscar(codigo)

    def cantidad_clientes(self) -> int:
        """Retorna la cantidad de clientes registrados"""
        # O(1): Consulta el tamaño de la tabla

        return len(self._clientes)
