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

# Estructuras

Se implementan desde cero mediante nodos y listas enlazadas contruidas sin uso de librerias externas.

Actualmente se han implementado:

- Nodo simple
- Lista enlazada simple
- Funciones recursivas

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

| Opción | Funcionalidad |
|---|---|
| 1 | Registrar un cliente. |
| 2 | Crear un pedido. |
| 3 | Consultar el historial de pedidos de un cliente. |
| 4 | Calcular el valor total de los pedidos usando recursión. |
| 5 | Contar los pedidos urgentes usando recursión. |
| 6 | Salir del sistema. |

## Ejecución de pruebas

Para comprobar el funcionamiento de las clases del modelo, ejecutar:

```bash
python pruebas.py
```

## Estado del proyecto

- [x] Fase 1: Nodos, listas enlazadas y recursión.
- [ ] Fase 2: Pilas, colas y tabla hash.
- [ ] Fase 3: Árbol binario de búsqueda.

## Documentación adicional

El archivo `ANALISIS.md` contiene la documentación
de las complejidades algorítmicas y las funciones
recursivas implementadas.

## Experimento de rendimiento 

Para comparar el rendimiento de búsqueda entre la lista enlazada y la tabla hash, ejecutar desde la carpeta principal del proyecto:

python experimento_hash.py

El experimento genera 10.000 clientes aleatorios y realiza 1.000 búsquedas en ambas estructuras, utilizando los mismos códigos para garantizar una comparación equivalente.

Los resultados y su respectivo análisis se encuentran documentados en el archivo ANALISIS.md.


