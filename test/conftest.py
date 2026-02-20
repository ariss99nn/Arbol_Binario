import pytest
from datetime import datetime

from src.catalogo import ArbolCatalogo
from src.models import RegistroLibro


@pytest.fixture
def libro_ejemplo() -> RegistroLibro:
    return RegistroLibro(
        isbn=5000,
        titulo="Libro de Prueba",
        autor="Autor Test",
        genero="Ficción",
        ejemplares=10,
        fecha_adquisicion=datetime(2024, 1, 15),
        seccion="Sala Test - Estante 0",
    )


@pytest.fixture
def catalogo() -> ArbolCatalogo:
    return ArbolCatalogo()


@pytest.fixture
def catalogo_poblado() -> ArbolCatalogo:
    """
    Retorna un árbol de catálogo con 7 libros.

    La estructura resultante es:
                5000
               /    \\
            3000    7000
            /  \\    /  \\
          2000 4000 6000 8000
    """
    arbol = ArbolCatalogo()
    isbs = [5000, 3000, 7000, 2000, 4000, 6000, 8000]

    for isbn in isbs:
        libro = RegistroLibro(
            isbn=isbn,
            titulo=f"Libro-{isbn}",
            autor=f"Autor-{isbn}",
            genero="General",
            ejemplares=5,
            fecha_adquisicion=datetime(2024, 6, 1),
            seccion="Sala Test",
        )
        arbol.insertar(libro)

    return arbol