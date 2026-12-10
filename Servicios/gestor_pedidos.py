from typing import Optional
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from modelo.cliente import Cliente
from modelo.pedido import Pedido, EstadoPedido
from modelo.operacion import Operacion


class GestorPedidos:
    """Gestiona los pedidos y las operaciones que hay en el sistema"""

    def __init__(self) -> None:
        """Inicializamos la estructura"""
        # O(1) Solo se crean las estructuras vacias

        self._cola: ColaPrioridad[Pedido] = ColaPrioridad()
        self._operaciones: Pila[Operacion] = Pila()
        self._siguiente_id: int = 1

    def crear_pedido(
        self,
        cliente: Cliente,
        descripcion: str,
        valor: float,
        barrio_destino: str,
        urgente: bool,
    ) -> Pedido:
        """Crea un pedido y lo registra en el sistema"""
        # O(1): insrta en el historial, la cola y la pila

        pedido = Pedido(
            self._siguiente_id,
            cliente.codigo,
            descripcion,
            valor,
            barrio_destino,
            urgente,
        )

        cliente.historial.insertar_final(pedido)
        self._cola.encolar(pedido, urgente)

        operacion = Operacion("CREAR", pedido, cliente=cliente)
        self._operaciones.apilar(operacion)

        self._siguiente_id += 1

        return pedido

    def asignar_siguiente(self) -> Optional[Pedido]:
        """Asigna el siguiente pedido segun su prioridad"""
        # O(1) ya que desencola un pedido y apila la operacion correspondiente

        if self._cola.esta_vacia():
            return None

        pedido = self._cola.desencolar()

        estado_anterior = pedido.estado

        pedido.estado = EstadoPedido.ASIGNADO

        operacion = Operacion("ASIGNAR", pedido, estado_anterior, posicion_anterior=0)

        self._operaciones.apilar(operacion)

        return pedido

    def ver_cola(self) -> str:
        """Retorna los pedido que estan en espera"""
        # O(n) ya que concatena cadenas en la cola

        if self._cola.esta_vacia():
            return "No hay pedidos en espera."

        return str(self._cola)

    def retirar_pedido(
        self, id_pedido: int, operacion: Optional[Operacion] = None
    ) -> Optional[Pedido]:
        """Retira un pedido directamente sin afectar el orden"""
        # O(n) Ya que debe recorrer los pedidos que hay pendientes

        encontrado = None

        cola = self._cola._urgentes

        for _ in range(2):
            cantidad = len(cola)

            for i in range(cantidad):
                pedido = cola.desencolar()

                if pedido.id == id_pedido and encontrado is None:
                    encontrado = pedido

                    if operacion is not None:
                        operacion.posicion_anterior = i

                else:
                    cola.encolar(pedido)

            cola = self._cola._normales

        return encontrado
    
    def reinsertar_pedido( self, pedido: Pedido, posicion: int) -> None:
        """Reinsertar un pedido en su posicion original"""
        # O(n) recorre la cola para volver a reinsertarlo
        
        if pedido.urgente:
            cola = self._cola._urgentes
        else:
            cola = self._cola._normales
        
        cantidad = len(cola)
        
        for i in range(cantidad + 1):
            
            if i == posicion:
                cola.encolar(pedido)
            else:
                actual = cola.desencolar()
                cola.encolar(actual)
                
    def cancelar_pedido(self, id_pedido: int) -> bool:
        """Cancela un pedido que se encuentra en espera"""
        # O(n) Ya que debe buscar el pedido t lo retira d ela cola
        
        operacion = Operacion("CANCELAR", None)
        
        pedido = self.retirar_pedido(id_pedido, operacion)
        
        if pedido is None:
            return False
        
        operacion.dato_afectado = pedido
        operacion.estado_anterior = pedido.estado
        
        pedido.estado = EstadoPedido.CANCELADO
        
        self._operaciones.apilar(operacion)
        
        return True
    
    def deshacer(self) -> bool:
        """Deshace la ultima operaciopn realizada"""
        # O(n) ya que puede recorrer la cola y el historial
        
        if self._operaciones.esta_vacia():
            return False
        
        operacion = self._operaciones.cima()
        pedido = operacion.dato_afectado
        
        if operacion.tipo == "CREAR":
            
            cliente = operacion.cliente
            
            if cliente is None:
                return False
            
            if self.retirar_pedido(pedido.id) is None:
                return False
            
            cliente.historial.eliminar(pedido)
        
        elif operacion.tipo == "ASIGNAR" or operacion.tipo == "CANCELAR":
            
            posicion = operacion.posicion_anterior
            
            if posicion is None:
                return False
            
            self.reinsertar_pedido(pedido, posicion)
            
            pedido.estado = operacion.estado_anterior
        
        else: return False
        
        self._operaciones.desapilar()
        
        return True
