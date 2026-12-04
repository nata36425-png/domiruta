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


# Experimento de rendimiento Lista enlazada vs Tabla hash

*** Objetivo ***

Con este experimento buscamos comoarar el rendimiento de la busqueda de muchos clientes mediante una lista enlazada simple y una tabla hash con encadenamiento, identificando las diferencias en sus tiempos de ejecución.

*** Metodologia ***

Para realizar el expermiento se implemento el archivo de experiemnto_hash.py, en dónde se generaron 10000 clientes con codigo saleatorios y estos fueron almacenadois tanto en la lista como en la tabla hash.

Los tiempos de ejecución se midieron utilizando la función time.perf_counter() de Python. La generación de clientes, su almacenamiento y la selección de los códigos se realizaron antes de iniciar la medición, con el propósito de evaluar únicamente el rendimiento de las búsquedas.

# Resultados 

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




