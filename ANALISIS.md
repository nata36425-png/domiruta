# ANÁLISIS DE COMPLEJIDAD — DomiRuta

## Fase 1: listas y recursión

### Tabla de complejidades
| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| ListaEnlazada | insertar_inicio | O(1) | Solo cambia la cabeza sin recorrer. | 
|ListaEnlazada |insertar_final| O(1) | Usa la cola comoo referencia sin recorrer. |
|ListaEnlazada | insertar_en  | O(n) | Va creciendo segun la posición que deba buscar y aumenta de uno en uno el tamaño. |
|ListaEnlazada | eliminar | O(n) |Ya que debe busar el dato en toda la lista y en el peor de los casos la recorre toda. |
|ListaEnlazada |  buscar | O(n) | Ya que en el peor de los casos debe recorrer toda la lista. | 
|ListaEnlazada | Obtener | O(n) | Ya que entre más alejada sea la psoicion más debe recorrer. |
| ListaEnlazada | __len__ | O(1) | Devuelve el contador _tamano. |
|ListaEnlazada | esta_vacia | O(1) | Ya que solo mira la cantidad de datos que tengamos y retorna si hay o no. |
| ListaEnlazada | __str__ | O(n) | Ya que debe busacar cada linea para devolver el texto, depende la cantidad de lineas y datos que hayan. | 


### Recursión
| Función | Tipo (lineal / de cola) | Tiempo | Espacio |
|---|---|---|---|
| sumar_valores | lineal | tiempo O(n) |espacio O(n) | por las llamadas pendientes que van surgiendo y la cantidad se datos por sumar | 
| contar_urgentes | lineal | Tiempo O(n) |espacio O(n) |  ya que recorre la lista buscando urgentes y los va sumando. | 
| buscar_recursivo | de cola | tiempo O(n) | espacio O(n) | ya que en el peor de los casos debe recorrer toda la lista si esta al final o no esta. |
| invertir_lista | lineal | Tiempo O(n) | espacio O(n) | Ya que recorre la lista, los invierte y pone la nueva cabeza, hay una llamada por nodo. |

Las complejidades corresponden al peor caso, comnsiderando a n como la cantidad de nodos de la lista.

### Límite de recursión de Python
En python, se maneja un limite de llamadas para una función recursiva, Python limita la profundidad de recursión a 1000 llamadas normalmente.
(se consulta con `sys.getrecursionlimit()`).

*** Por que ocurre? ***: Cada llamada recursiva ocupa espacio en la pilade llamadas, python establece este limite para evitar un desbordamiento de la pila. Cuando el limite de profundidad se supera, la pila se llena, llenamos la memoria y ya esta en un desbordamiento cuando superamos la capacidad de la pila. 

*** Que sucede ***: 

Python genera una excepción llamada "RecursionError" e interrumpe la ejecución de la función si el error no se controla.

***¿Cómo afecta a DomiRuta?***

Si un cliente tiene un historial con una cantidad muy grande de pedidos, las funciones recursivas que se llaman podrian superar el limite de profundidad permitido por Python.

## Fase 2: Pilas, colas y tabla hash

### Pila
| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| Pila | __init__ | O(1) | Ya que inicializamos los atributos. |
| Pila | apilar | O(1) | Ya que Inserta el nodo sin recorrer nada. |
| Pila | desapilar | O(1) | Ya que elimina el nodo de la cima sin recorrer nada. |
| Pila | cima | O(1) | Ya que accede de una vez a la cima sin recorridos. |
| Pila | esta_vacia | O(1) | Ya que comprueba directamente la cima. |
| Pila | __len__ | O(1) | Ya que retorna directamente su tamaño. |

Todas las operaciones principales tienen complejidad constante debido a que se realizan directamente sobre la cima de la pila.

### Cola
| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| Cola | | __init__ | O(1) | Ya que inicializa los atributos. |
| Cola | encolar | O(1) | usa la referencia al fin, sin recorrer nada. |
| Cola | desencolar | O(1) | solo mueve la referencia al frente. |
| Cola | frente | O(1) | solo lee la referencia al frente. |
| Cola | esta_vacia | O(1) | Mira el frente de la cola para ver si esta vacia o no. |
| Cola | __len__ | O(1) | Retorna el tamaño. |

Mantener referencias al frente y al final permite realizar las operaciones de inserción y eliminación sin recorrer toda la estructura.

### Cola de prioridad
| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| ColaPrioridad | __init__ | O(1) | Inicializa los atributos. |
| ColaPrioridad | encolar | O(1) | solo encola en una de las dos colas internas. |
| ColaPrioridad |desencolar | O(1) | revisa urgentes primero, luego normales. |
| ColaPrioridad | esta_vacia | O(1) | Mira el frente de la cola de prioridad. |
| ColaPrioridad | __len__ | O(1) | Retorna el total de ambas colas. |

### TablaHash
| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| TablaHash | __init__ | o(1) | Ya que inicia el arreglo con tamaño fijo con 11 posiciones. |
| TablaHash | __hash | o(1) | Ya que realiza una operación. |
| TablaHash | insertar | o(1) | ya que solo se inserta y con redimensionamiento ella misma crece. |
| TablaHash | buscar | o(1) | Ya que busca directamente la clave en la posición que se da. |
| TablaHash | eliminar | o(1) | Ya que elimina el dato en la posicion dada. |
| TablaHash | factor_carga | o(1) | Ya que realiza una operación. |
| TablaHash | __len__ | o(1) | Mira la cantidad de datos de la tabla.. |
| TablaHash | es_primo | o(1) | Ya que mira el numero e indica si es primo o no |
| TablaHash | _redimensionar | o(n) | Ya que debe ordenar de nuevo cada elemento |


# Experimento de rendimiento Lista enlazada vs Tabla hash

*** Objetivo ***

Con este experimento buscamos comoarar el rendimiento de la busqueda de muchos clientes mediante una lista enlazada simple y una tabla hash con encadenamiento, identificando las diferencias en sus tiempos de ejecución.

*** Metodologia ***

Para realizar el expermiento se implemento el archivo de experiemnto_hash.py, en dónde se generaron 10000 clientes con codigo saleatorios y estos fueron almacenadois tanto en la lista como en la tabla hash.

Los tiempos de ejecución se midieron utilizando la función time.perf_counter() de Python. La generación de clientes, su almacenamiento y la selección de los códigos se realizaron antes de iniciar la medición, con el propósito de evaluar únicamente el rendimiento de las búsquedas.

## Resultados 

Característica        |    Lista enlazada   |     Tabla hash   |
 
Cantidad de clientes  |        10.000       |      10.000      |     

Cantidad de búsquedas |        1.000        |      1.000       |

Tiempo total (s)      |       0.182693      |     0.000591     |

Tiempo promedio 
por búsqueda (s)      |  0.000182693        |     0.000000591  |

Complejidad temporal 
esperada              |         O(n)        |          O(1)    |

Complejidad temporal
 en el peor caso      |         O(n)        |          O(n)    |

*** Analñisis de los resultados ***

Los resultados obtenidos muestran que la tabla hash presentó un mejor rendimiento en la búsqueda de clientes. Mientras que la lista enlazada necesitó 0.182693 segundos para realizar las 1.000 búsquedas, la tabla hash necesitó únicamente 0.000591 segundos.
En esta ejecución, la tabla hash presentó un factor de aceleración de aproximadamente 309.13 y una reducción del tiempo de búsqueda del 99.68 %.

Esta diferencia se debe a que la lista enlazada realiza un recorrido secuencial de sus nodos hasta encontrar el cliente solicitado. Por otro lado, la tabla hash utiliza una función módulo para calcular directamente la posición donde puede encontrarse el cliente, reduciendo la cantidad de comparaciones necesarias.

## Fase 3: Arbol binario de busqueda BST

| Estructura | Método | Complejidad | Justificación |
|---|---|---|---|
| ArbolsBst | __init__ | O(1) | Ya que solo establecemos atributos. | 
| ArbolsBst | insertar | O(log n) O(n) | Ya que usa la altura del arbol. | 
| ArbolsBst | buscar | O(n) | Ya que depende de la altura del arbol. | 
| ArbolsBst | eliminar | O(n) | Ya que depende de la altura del arbol.  | 
| ArbolsBst | minimo | O(n) | Ya que depende de la altura del arbol. | 
| ArbolsBst | maximo | O(n) | Ya que depende de la altura del arbol. | 
| ArbolsBst | altura | O(n) | Ya que depende de la cantidad de aristas. | 
| ArbolsBst | contar_nodos | O(n) | Ya que recorre todos los nodos del arbol una vez. | 
| ArbolsBst | contar_hojas | O(n) | Ya que debe recorrer cada nodo. | 
| ArbolsBst | preorden | O(n) | Ya que debe recorrer los nodos.  | 
| ArbolsBst | inorden | O(n) | Ya que debe recorrer los nodos.  | 
| ArbolsBst | postorden | O(n) | Ya que debe recorrer los nodos.  | 
| ArbolsBst | por_niveles | O(n) | Ya que cada nodo se encola y desencola y se almacena una sola vez. | 
| ArbolsBst | buscar_rango | O(n) | en el peor de los casos debe recorrer todos los nodos. | 

### Fase 3: DirectorioClientes

| Estructura | Método | Complejidad temporal | Justificación |
|---|---|---|---|
| DirectorioClientes | __init__ | O(1) | Iniciamos una tabla hash de capacidad fija. |
| DirectorioClientes | registrar_cliente | O(1) esperado amortizado | Sin contar la busqueda del codigo y solo registramos al cliente. |
| DirectorioClientes | buscar_cliente | O(1) promedio, O(n) peor caso |  Ya que en el peor de los casos debe buscar a todos los clientes. |
| DirectorioClientes | cantidad_clientes | O(1) | Consulta el tamaño de la tabla. |
| DirectorioClientes |  listar_clientes_ordenados | O(n) | Ya que losta cliente por clinete. |
| DirectorioClientes | clientes_por_rango | O(n) | En el peor de los casos que deba recorrer todos los nodos. |

El registro de clientes depende de la altura del BST y del costo de inserción en la tabla hash.

En caso de que la tabla hash necesite redimensionarse, el registro tendrá un costo adicional temporal asociado a la reubicación de elementos y al cálculo de la nueva capacidad.

### Fase 3: GestorPedidos

El gestor de pedidos integra las listas enlazadas, la pila y la cola de prioridad.

| Estructura | Método | Complejidad temporal | Justificación |
|---|---|---|---|
| GestorPedidos | __init__ | O(1) | inicia los atributos |
| GestorPedidos | crear_pedido | O(1) | Ya que solo crea el pedido, sin recorrer |
| GestorPedidos | asignar_siguiente | O(1) | ya que desencola un pedido y apila la operacion correspondiente |
| GestorPedidos | cancelar_pedido | O(n) | Ya que debe buscar el pedido y lo retira de la cola |
| GestorPedidos | _retirar_pedido | O(n) | Ya que debe recorrer los pedidos que hay pendientes |
| GestorPedidos | _reinsertar_pedido | O(n) |  recorre la cola para volver a reinsertarlo |
| GestorPedidos | deshacer | O(n) | ya que puede recorrer la cola y el historial |
| GestorPedidos | ver_cola | O(n) en el peor caso de concatenación | ya que concatena cadenas en la cola |

