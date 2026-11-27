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
| ListaEnlazada | len | O(1) | Devuelve el contador _tamano. |
|ListaEnlazada | esta_vacia | O(1) | Ya que solo mira la cantidad de datos que tengamos y retorna si hay o no. |
| ListaEnlazada | str | O(n) | Ya que debe busacar cada linea para devolver el texto, depende la cantidad de lineas y datos que hayan. | 


### Recursión
| Función | Tipo (lineal / de cola) | Tiempo | Espacio |
|---|---|---|---|
| sumar_valores | lineal | tiempo O(n) |espacio O(n) | por las llamadas pendientes que van surgiendo y la cantidad se datos por sumar | 
| contar_urgentes | lineal | Tiempo O(n) |espacio O(n) |  ya que recorre la lista buscando urgentes y los va sumando. | 
| buscar_recursivo | de cola | tiempo O(n) | espacio O(n) | ya que en el peor de los casos debe recorrer toda la lista si esta al final o no esta. |
| invertir_lista | lineal | Tiempo O(n) | espacio O(n) | Ya que recorre la lista, los invierte y pone la nueva cabeza, hay una llamada por nodo. |

### Límite de recursión de Python
En python, se maneja un limite de llamadas pafra una función recursiva, python Python limita la profundidad de recursión a 1000 llamadas
(se consulta con `sys.getrecursionlimit()`).

*** Por que ocurre? ***: Cuando el limite de profundidad se supera, la pila se llena, llenamos la memoria y ya esta en un desbordamiento cuando superamos la capacidad de la pila. 

*** Que sucede ***: 

