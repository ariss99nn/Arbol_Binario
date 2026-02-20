import os
import pytest
from datetime import datetime
from src.models import RegistroLibro
from src.catalogo import ArbolCatalogo


# ==================================================================
# Inserción
# ==================================================================

class TestInsercion:

    def test_insertar_primer_libro_es_raiz(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)

        assert catalogo.root is not None
        assert catalogo.root.data.isbn == 5000
        assert catalogo.size == 1

    def test_insertar_isbn_menor_va_a_izquierda(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)  # ISBN 5000 (raíz)
        libro_menor = RegistroLibro(3000, "B", "A", "G", 2, datetime.now(), "S")
        catalogo.insertar(libro_menor)

        assert catalogo.root.left is not None
        assert catalogo.root.left.data.isbn == 3000
        assert catalogo.size == 2

    def test_insertar_isbn_mayor_va_a_derecha(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)  # ISBN 5000 (raíz)
        libro_mayor = RegistroLibro(8000, "C", "A", "G", 1, datetime.now(), "S")
        catalogo.insertar(libro_mayor)

        assert catalogo.root.right is not None
        assert catalogo.root.right.data.isbn == 8000
        assert catalogo.size == 2

    def test_insertar_isbn_duplicado_suma_ejemplares(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)   # 10 ejemplares
        catalogo.insertar(libro_ejemplo)   # +10 ejemplares

        encontrado = catalogo.buscar(5000)
        assert encontrado is not None
        assert encontrado.ejemplares == 20
        assert catalogo.size == 1  # sigue siendo un solo título


# ==================================================================
# Búsqueda
# ==================================================================

class TestBusqueda:

    def test_buscar_isbn_existente(self, catalogo_poblado):
        resultado = catalogo_poblado.buscar(7000)

        assert resultado is not None
        assert resultado.isbn == 7000
        assert resultado.titulo == "Libro-7000"

    def test_buscar_isbn_no_existente_retorna_none(self, catalogo_poblado):
        resultado = catalogo_poblado.buscar(9999)

        assert resultado is None

    def test_buscar_en_catalogo_vacio_retorna_none(self, catalogo):
        resultado = catalogo.buscar(1234)

        assert resultado is None


# ==================================================================
# Recorrido inorder
# ==================================================================

class TestRecorrido:

    def test_recorrido_inorder_produce_isbn_ascendente(self, catalogo_poblado):
        isbs = [libro.isbn for libro in catalogo_poblado.recorrer_inorder()]

        assert isbs == sorted(isbs)
        assert isbs == [2000, 3000, 4000, 5000, 6000, 7000, 8000]

    def test_recorrido_inorder_catalogo_vacio(self, catalogo):
        resultado = list(catalogo.recorrer_inorder())

        assert resultado == []


# ==================================================================
# Persistencia JSON
# ==================================================================

class TestPersistencia:

    def test_guardar_y_recargar_preserva_datos(self, catalogo_poblado, tmp_path):
        archivo = str(tmp_path / "catalogo_test.json")

        catalogo_poblado.guardar_en_json(archivo)
        assert os.path.exists(archivo)

        nuevo_catalogo = ArbolCatalogo()
        nuevo_catalogo.cargar_desde_json(archivo)

        assert nuevo_catalogo.size == 7
        assert nuevo_catalogo.buscar(5000).titulo == "Libro-5000"
        assert nuevo_catalogo.buscar(2000).titulo == "Libro-2000"

    def test_recorrido_inorder_post_carga_sigue_ordenado(self, catalogo_poblado, tmp_path):
        archivo = str(tmp_path / "catalogo_orden.json")
        catalogo_poblado.guardar_en_json(archivo)

        nuevo_catalogo = ArbolCatalogo()
        nuevo_catalogo.cargar_desde_json(archivo)

        isbs = [libro.isbn for libro in nuevo_catalogo.recorrer_inorder()]
        assert isbs == sorted(isbs)

    def test_cargar_archivo_inexistente_no_lanza_excepcion(self, catalogo):
        catalogo.cargar_desde_json("ruta/no/existe/catalogo.json")

        assert catalogo.size == 0
        assert catalogo.root is None


# ==================================================================
# Eliminación
# ==================================================================

class TestEliminacion:

    def test_eliminar_nodo_hoja(self, catalogo_poblado):
        exito = catalogo_poblado.eliminar(2000)  # 2000 es hoja (hijo izq de 3000)

        assert exito is True
        assert catalogo_poblado.buscar(2000) is None
        assert catalogo_poblado.size == 6

    def test_eliminar_nodo_un_hijo(self, catalogo_poblado):
        # Primero eliminamos 2000 para que 3000 quede con solo un hijo (4000)
        catalogo_poblado.eliminar(2000)
        exito = catalogo_poblado.eliminar(3000)

        assert exito is True
        assert catalogo_poblado.buscar(3000) is None
        assert catalogo_poblado.buscar(4000) is not None  # el hijo sobrevive
        assert catalogo_poblado.size == 5

    def test_eliminar_nodo_dos_hijos(self, catalogo_poblado):
        exito = catalogo_poblado.eliminar(3000)  # tiene hijos 2000 y 4000

        assert exito is True
        assert catalogo_poblado.buscar(3000) is None
        assert catalogo_poblado.buscar(2000) is not None
        assert catalogo_poblado.buscar(4000) is not None
        assert catalogo_poblado.size == 6

    def test_eliminar_isbn_inexistente_retorna_false(self, catalogo_poblado):
        exito = catalogo_poblado.eliminar(9999)

        assert exito is False
        assert catalogo_poblado.size == 7

    def test_eliminar_raiz(self, catalogo_poblado):
        exito = catalogo_poblado.eliminar(5000)  # raíz

        assert exito is True
        assert catalogo_poblado.buscar(5000) is None
        assert catalogo_poblado.size == 6

        # El resto del árbol debe seguir accesible
        isbs = [libro.isbn for libro in catalogo_poblado.recorrer_inorder()]
        assert isbs == sorted(isbs)


# ==================================================================
# Propiedad size
# ==================================================================

class TestSize:

    def test_size_inicial_es_cero(self, catalogo):
        assert catalogo.size == 0

    def test_size_aumenta_con_inserciones(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)
        assert catalogo.size == 1

    def test_size_no_aumenta_con_duplicados(self, catalogo, libro_ejemplo):
        catalogo.insertar(libro_ejemplo)
        catalogo.insertar(libro_ejemplo)
        assert catalogo.size == 1

    def test_size_disminuye_al_eliminar(self, catalogo_poblado):
        catalogo_poblado.eliminar(2000)
        assert catalogo_poblado.size == 6