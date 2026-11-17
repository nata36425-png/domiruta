from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from estructuras.lista_enlazada import ListaEnlazada
from main import buscar_cliente, registrar_cliente, mostrar_menu, main


def con_entradas(entradas: list, funcion, *args):
    """Ejecuta funcion con input() simulado y devuelve (resultado, texto impreso)."""
    salida = StringIO()
    with patch("builtins.input", side_effect=entradas):
        with redirect_stdout(salida):
            resultado = funcion(*args)
    return resultado, salida.getvalue()


def prueba_registrar_cliente_valido() -> None:
    clientes = ListaEnlazada()
    con_entradas(["1", "Ana", "300", "Centro"], registrar_cliente, clientes)
    assert len(clientes) == 1, f"tamaño {len(clientes)}"
    assert buscar_cliente(clientes, 1).nombre == "Ana"


def prueba_registrar_codigo_repetido() -> None:
    clientes = ListaEnlazada()
    con_entradas(["1", "Ana", "300", "Centro"], registrar_cliente, clientes)
    _, texto = con_entradas(["1"], registrar_cliente, clientes)
    assert len(clientes) == 1, "registro un codigo repetido"
    assert "Ya existe" in texto


def prueba_registrar_codigo_con_letras() -> None:
    clientes = ListaEnlazada()
    _, texto = con_entradas(["abc"], registrar_cliente, clientes)
    assert len(clientes) == 0
    assert "invalido" in texto, f"imprimio: {texto!r}"


def prueba_registrar_nombre_vacio() -> None:
    clientes = ListaEnlazada()
    _, texto = con_entradas(["1", "", "300", "Centro"], registrar_cliente, clientes)
    assert len(clientes) == 0, "registro un cliente sin nombre"
    assert "incompletos" in texto


def prueba_mostrar_menu() -> None:
    opcion, _ = con_entradas(["3"], mostrar_menu)
    assert opcion == 3
    opcion, _ = con_entradas(["hola"], mostrar_menu)
    assert opcion == 0, "con letras debe devolver 0"


def prueba_main_sesion_completa() -> None:
    # letras, opción inexistente, registrar a Ana, salir
    entradas = ["abc", "9", "1", "1", "Ana", "300", "Centro", "5"]
    _, texto = con_entradas(entradas, main)
    assert (
        texto.count("Opcion invalida") == 2
    ), f"encontro {texto.count('Opcion invalida')} veces; imprimio: {texto!r}"
    assert "Cliente Ana registrado" in texto
    assert "Hasta pronto" in texto


def ejecutar(prueba) -> None:
    """Ejecuta una prueba y muestra PASA, FALLA o ERROR en la terminal."""
    try:
        prueba()
        print(f"PASA   {prueba.__name__}")
    except AssertionError as error:
        print(f"FALLA  {prueba.__name__} {error}")
    except Exception as error:
        print(f"ERROR  {prueba.__name__} {type(error).__name__}: {error}")


if __name__ == "__main__":
    ejecutar(prueba_registrar_cliente_valido)
    ejecutar(prueba_registrar_codigo_repetido)
    ejecutar(prueba_registrar_codigo_con_letras)
    ejecutar(prueba_registrar_nombre_vacio)
    ejecutar(prueba_mostrar_menu)
    ejecutar(prueba_main_sesion_completa)
