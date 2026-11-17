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

| ListaDoble | insertar_inicio | O(1) | solo cambia la cabeza y su vecino inmediato.|
|ListaDoble | insertar_final | O(1) | usa la referencia a la cola, sin recorrer nada.|
|ListaDoble | insertar_en | O(n) | en el caso del medio hay que avanzar hasta la posición.| 
|ListaDoble |eliminar | O(n) | en el peor caso recorre toda la lista buscando el dato.|
|ListaDoble | buscar | O(n) | en el peor caso, si no encuentra un dato recorrera toda la lista.| 
|ListaDoble |obtener | O(n) ya que entre más alejada sea la posicion, más recorrido hara el for y dara n pasos. | 
|ListaDoble | len | O(1) Ya que retorna solo el contador _tamano. | 
|ListaDoble | esta_vacia | O(1) | Solo mira si hay datos para poder decir si esta vacia o no. |
|ListaDoble | str | O(n) Debe recorrer cada nodo para obtener el texto y los atributos que este va a llevar. | 
|ListaDoble | imprimir_reversa | O(n) | Ya que voltea toda la lista recorriendo desde el ultimo hasta el nodo inicial. |

### Recursión
| Función | Tipo (lineal / de cola) | Tiempo | Espacio |
|---|---|---|---|
| sumar_valores | lineal | tiempo O(n) |espacio O(n) | por las llamadas pendientes que van surgiendo y la cantidad se datos por sumar | 
| contar_urgentes | lineal | Tiempo O(n) |espacio O(n) |  ya que recorre la lista buscando urgentes y los va sumando. | 
| buscar_recursivo | de cola | tiempo O(n) | espacio O(n) | ya que en el peor de los casos debe recorrer toda la lista si esta al final o no esta. |
| imprimir_reversa_recursivo | lineal | Tiempo O(n) | espacio O(n) | ya que tiene llamadas pendientes y se debe esperar a que se muestren los ultimos para seguir al otro nodo. |
| invertir_lista | lineal | Tiempo O(n) | espacio O(n) | Ya que recorre la lista, los invierte y pone la nueva cabeza, hay una llamada por nodo. |

### Límite de recursión de Python
En python, se maneja un limite de llamadas pafra una función recursiva, python Python limita la profundidad de recursión a 1000 llamadas
(se consulta con `sys.getrecursionlimit()`).

*** Por que ocurre? ***: Cuando el limite de profundidad se supera, la pila se llena, llenamos la memoria y ya esta en un desbordamiento cuando superamos la capacidad de la pila. 

*** Que sucede ***: 

