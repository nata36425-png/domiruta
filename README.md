# DomiRuta
Proyecto final estructura de datos

# Descripción del proyecto

DomiRuta es un istema de gestión de domicilios para la ciudad de Manizales desarrollado en Pythomn que permite registrar clientes, gestionar sus pedidos y consultar su información mediante estructuras de datos implementadas desde cero. 

El proyecto busca aplicar conocimientos adquiridos a lo largo de la asignatura de Estructura de Datos mediante la solución de un problema relacionado con la gestión de domicilios en la ciudad de Manizales implemnetando los temas vistos en clase para dar resolución a la problematica propuesta.

# Información parte académica

- Universidad: Universidad de Caldas
- Carrera: Ingenieria en Informatica
- Materia: Estructiura de Datos 
- Docente: Julian David Buitrago

# Integrantes:

- Natalia Correa Martin
- Samuel Herrera Chalarca

# Herramientas usadas

- Python 3.13.7
- Visual studio code
- Github
- Git
# Objetivo general 

Desarrollar un sistema de gestión de clientes y pedidos
mediante la implementación e integración de diferentes
estructuras de datos en Python

# Estructuras

Se implementan desde cero mediante nodos y listas enlazadas contruidas sin uso de librerias externas.

Actualmente se han implementado:

- Nodo simple
- Lista enlazada simple
- Funciones recursivas
- Pila
- Cola
- ColaPrioridad
- TablaHash
- NodoArbol
- ArbolBST

# Organización del proyecto

 domiruta/
    ├── docs/
    ├── estructuras/
    │   ├── __init__.py
    │   ├── nodo.py
    │   └── lista_enlazada.py
    │   └── pila.py
    │   └── cola.py
    │   └── cola_prioridad.py
    │   └── tabla_hash.py
    │   └── arbol_bst.py
    ├── modelo/
    │   ├── __init__.py
    │   ├── cliente.py
    │   ├── pedido.py
    │   └── operacion.py
    ├── servicios/
    │   └── __init__.py
    |   └── directorio_clientes.py
    |   └── gestor_pedidos.py
    ├── util/
    │   ├── __init__.py
    │   └── recursion.py
    ├── .gitignore
    ├── ANALISIS.md
    ├── main.py
    ├── pruebas.py
    └── README.md
    └── experimento_hash.py

### Fase 1: Listas enlazadas y recursividad

Se implementó una lista simplemente enlazada mediante
nodos genéricos.

Esta estructura se utiliza para almacenar el historial
de pedidos de cada cliente.

También se desarrollaron las siguientes funciones
recursivas:

- sumar_valores
- contar_urgentes
- buscar_recursivo
- invertir_lista

Etiqueta Git: `v1-listas`.

### Fase 2: Pilas, colas y tabla hash

Se implementaron las siguientes estructuras:

- Pila.
- Cola.
- Cola de prioridad.
- Tabla hash con encadenamiento separado.
- Redimensionamiento mediante números primos.

La pila permite deshacer operaciones relacionadas
con la creación, asignación y cancelación de pedidos.

La cola de prioridad utiliza dos colas internas para
atender primero los pedidos urgentes y posteriormente
los normales, respetando el orden de llegada dentro
de cada nivel de prioridad.

La tabla hash permite registrar y buscar clientes
mediante su código.

También se desarrolló un experimento para comparar
el rendimiento de búsqueda de la lista enlazada
frente a la tabla hash.

Etiqueta Git: `v2-lineales`.

### Fase 3: Árbol binario de búsqueda (BST)

Se implementó un árbol binario de búsqueda genérico
con las siguientes operaciones:

- Inserción.
- Búsqueda.
- Eliminación de nodos con cero, uno y dos hijos.
- Obtención del mínimo y máximo.
- Cálculo recursivo de la altura.
- Conteo recursivo de nodos y hojas.
- Recorrido preorden.
- Recorrido inorden.
- Recorrido postorden.
- Recorrido por niveles.
- Búsqueda por rango con poda.

El BST se integró con la tabla hash mediante la clase
DirectorioClientes.

Esta integración permite realizar búsquedas eficientes
por código y generar reportes ordenados de clientes.

Etiqueta Git: `v3-arboles`

# Instrucciones de ejecución

## 1. Clonar el repositorio 

```bash
git clone https://github.com/nata36425-png/domiruta.git
```
## 2. Ingresar a la carpeta del proyecto

```bash
cd domiruta
```

## 3. Ejecutar el programa desde el main.py

```bash
python main.py
```
No se necesitan librerias externas para su ejecución

## Menú principal

```text
========== DOMIRUTA ==========

1. Registrar cliente
2. Buscar cliente
3. Crear pedido
4. Asignar siguiente pedido
5. Cancelar pedido
6. Deshacer la última operación
7. Ver la cola de espera
8. Mostrar el historial
9. Mostrar el total de pedidos
10. Pedidos urgentes
11. Listar clientes ordenados
12. Consultar clientes por rango
13. Salir
```
### Descripción de las opciones

| Opción | Funcionalidad |
|---|---|
| 1 | Registra un cliente mediante su código, nombre, teléfono y barrio. |
| 2 | Busca un cliente registrado mediante su código. |
| 3 | Crea un pedido y lo agrega al historial y a la cola de prioridad. |
| 4 | Asigna el siguiente pedido respetando la prioridad y el orden de llegada. |
| 5 | Cancela un pedido que se encuentra en espera. |
| 6 | Revierte la última operación registrada sobre los pedidos. |
| 7 | Muestra los pedidos urgentes y normales pendientes. |
| 8 | Consulta el historial de pedidos de un cliente. |
| 9 | Calcula recursivamente el valor total de los pedidos del historial. |
| 10 | Cuenta recursivamente los pedidos urgentes del historial. |
| 11 | Genera un reporte de clientes ordenados por código mediante el recorrido inorden. |
| 12 | Consulta clientes cuyos códigos se encuentran dentro de un rango. |
| 13 | Finaliza la ejecución del programa. |

---
## Funcionamiento del sistema

### Registro de clientes

Los clientes se registran mediante un código entero
positivo y único.

Cada cliente se almacena simultáneamente en una tabla
hash y en un árbol binario de búsqueda.

Ambas estructuras contienen referencias al mismo
objeto Cliente.

### Gestión de pedidos

Cada pedido contiene:

- Identificador generado automáticamente.
- Código del cliente.
- Descripción.
- Valor.
- Barrio de destino.
- Indicador de urgencia.
- Estado del pedido.

Los estados definidos mediante la enumeración
EstadoPedido son:

- EN_ESPERA
- ASIGNADO
- ENTREGADO
- CANCELADO

El menú actual permite crear, asignar y cancelar
pedidos, así como deshacer estas operaciones.

El estado ENTREGADO se encuentra definido en el
modelo, aunque actualmente no cuenta con una opción
específica en el menú.

### Gestión de prioridades

Los pedidos urgentes se atienden antes que los
pedidos normales.

Entre pedidos de igual prioridad se conserva el
orden de llegada.

### Deshacer operaciones

El sistema utiliza una pila para almacenar las
operaciones realizadas sobre los pedidos.

La opción Deshacer permite:

- Eliminar un pedido cuya creación fue la última
  operación realizada.
- Revertir la asignación de un pedido.
- Revertir la cancelación de un pedido.
- Recuperar el estado anterior del pedido.
- Restaurar su posición anterior dentro de la cola.

### Reportes de clientes

El recorrido inorden del BST permite mostrar todos
los clientes ordenados de forma ascendente por código.

Las consultas por rango permiten obtener únicamente
los clientes cuyos códigos se encuentran entre dos
límites inclusivos.

Para mejorar la eficiencia, se utiliza la poda de
ramas que no pueden contener resultados válidos.

---

## Diagrama de clases

El sistema se encuentra organizado en tres paquetes
principales:

- estructuras
- modelo
- servicios

El diagrama representa las clases, sus atributos,
métodos, relaciones y multiplicidades.

![Diagrama del sistema DomiRuta](docs/Diagrama del sistema DomiRuta.png)

El archivo editable de StarUML se encuentra disponible
en:

[Diagrama editable](docs/diagrama_clases.mdj)

---

## Ejecución de pruebas

Para comprobar el funcionamiento de las clases del modelo, ejecutar:

```bash
python pruebas.py
```
### Pruebas obligatorias

| N.º | Caso de prueba | Estado |
|---|---|---|
| 1 | Eliminar de una lista vacía. | Superada |
| 2 | Invertir recursivamente la lista 1, 2, 3, 4. | Superada |
| 3 | Crear un pedido, cancelarlo y deshacer. | Superada |
| 4 | Comprobar el orden de salida B, D, A, C de la cola de prioridad. | Superada |
| 5 | Comprobar las colisiones de las claves 3, 14 y 25. | Superada |
| 6 | Insertar 12 elementos y comprobar el redimensionamiento de la tabla hash. | Superada |
| 7 | Comprobar el recorrido inorden del BST. | Superada |
| 8 | Eliminar la raíz de un BST con dos hijos. | Superada |

Resultado: 8 de 8 pruebas obligatorias superadas.

También se realizaron pruebas adicionales para
verificar las operaciones individuales, las
validaciones y las funcionalidades del menú.

## Estado del proyecto

- [x] Fase 1: Nodos, listas enlazadas y recursión.
- [x] Fase 2: Pilas, colas y tabla hash.
- [x] Fase 3: Árbol binario de búsqueda.

## Documentación adicional

El archivo `ANALISIS.md` contiene la documentación
de las complejidades algorítmicas y las funciones
recursivas implementadas.

## Experimento de rendimiento 

Para comparar el rendimiento de búsqueda entre la lista enlazada y la tabla hash, ejecutar desde la carpeta principal del proyecto:

python experimento_hash.py

El experimento genera 10.000 clientes aleatorios y realiza 1.000 búsquedas en ambas estructuras, utilizando los mismos códigos para garantizar una comparación equivalente.

Los resultados y su respectivo análisis se encuentran documentados en el archivo ANALISIS.md.

## Análisis de complejidad

El análisis detallado de las estructuras de datos
y los algoritmos implementados se encuentra en
el archivo ANALISIS.md.

[Consultar análisis completo](ANALISIS.md)

---

## Control de versiones

El proyecto se desarrolló utilizando Git y GitHub
para registrar los avances de cada fase.

| Etiqueta | Descripción |
|---|---|
| v1-listas | Listas enlazadas y recursividad. |
| v2-lineales | Pilas, colas, cola de prioridad y tabla hash. |
| v3-arboles | Árbol binario de búsqueda e integración final. |

---

## Conclusión

DomiRuta Manizales permitió aplicar diferentes
estructuras de datos a un problema relacionado
con la gestión de clientes y pedidos.

La integración de listas enlazadas, pilas, colas,
tabla hash y árboles binarios de búsqueda permitió
comprender la importancia de seleccionar las
estructuras adecuadas según las necesidades
del sistema.

Mediante las pruebas realizadas se comprobó el
funcionamiento de las estructuras y su integración,
fortaleciendo los conocimientos de programación,
recursividad, complejidad algorítmica y trabajo
colaborativo.

---


