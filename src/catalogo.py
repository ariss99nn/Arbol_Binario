import json
import os
from typing import Generator, Optional, Tuple
from .models import RegistroLibro
from .node import NodoCatalogo


class ArbolCatalogo:
    
    def __init__(self) -> None:
        self.root: Optional[NodoCatalogo] = None
        self._size: int = 0  # Número de títulos únicos en el catálogo

    # ==================================================================
    # Propiedades
    # ==================================================================

    @property
    def size(self) -> int:
        return self._size

    # ==================================================================
    # Inserción
    # ==================================================================

    def insertar(self, libro: RegistroLibro) -> None:
        
        if self.root is None:
            self.root = NodoCatalogo(libro)
            self._size += 1
        else:
            self._insertar_recursivo(self.root, libro)

    def _insertar_recursivo(self, actual: NodoCatalogo, libro: RegistroLibro) -> None:
        
        if libro.isbn < actual.data.isbn:
            if actual.left is None:
                actual.left = NodoCatalogo(libro)
                self._size += 1
            else:
                self._insertar_recursivo(actual.left, libro)

        elif libro.isbn > actual.data.isbn:
            if actual.right is None:
                actual.right = NodoCatalogo(libro)
                self._size += 1
            else:
                self._insertar_recursivo(actual.right, libro)

        else:
            # ISBN duplicado → acumulamos ejemplares
            print(
                f"ISBN {libro.isbn} ya existe en el catálogo. "
                f"Se suman {libro.ejemplares} ejemplar(es) al registro existente."
            )
            actual.data.ejemplares += libro.ejemplares

    # ==================================================================
    # Búsqueda
    # ==================================================================

    def buscar(self, isbn: int) -> Optional[RegistroLibro]:
        
        return self._buscar_recursivo(self.root, isbn)

    def _buscar_recursivo(
        self, actual: Optional[NodoCatalogo], isbn: int) -> Optional[RegistroLibro]:
        
        if actual is None:
            return None
        if actual.data.isbn == isbn:
            return actual.data
        if isbn < actual.data.isbn:
            return self._buscar_recursivo(actual.left, isbn)
        return self._buscar_recursivo(actual.right, isbn)

    # ==================================================================
    # Eliminación
    # ==================================================================

    def eliminar(self, isbn: int) -> bool:
        
        self.root, eliminado = self._eliminar_recursivo(self.root, isbn)
        if eliminado:
            self._size -= 1
        return eliminado

    def _eliminar_recursivo(
        self, actual: Optional[NodoCatalogo], isbn: int) -> Tuple[Optional[NodoCatalogo], bool]:
        
        if actual is None:
            return actual, False

        if isbn < actual.data.isbn:
            actual.left, eliminado = self._eliminar_recursivo(actual.left, isbn)

        elif isbn > actual.data.isbn:
            actual.right, eliminado = self._eliminar_recursivo(actual.right, isbn)

        else:
            # Nodo encontrado
            if actual.left is None:
                return actual.right, True
            if actual.right is None:
                return actual.left, True

            # Dos hijos: reemplazar con el sucesor inorden (mínimo del subárbol derecho)
            sucesor = self._nodo_minimo(actual.right)
            actual.data = sucesor.data
            actual.right, _ = self._eliminar_recursivo(actual.right, sucesor.data.isbn)
            return actual, True

        return actual, eliminado

    def _nodo_minimo(self, nodo: NodoCatalogo) -> NodoCatalogo:
        
        actual = nodo
        while actual.left is not None:
            actual = actual.left
        return actual

    # ==================================================================
    # Recorridos
    # ==================================================================

    def recorrer_inorder(self) -> Generator[RegistroLibro, None, None]:
        yield from self._inorder_recursivo(self.root)

    def _inorder_recursivo(
        self, actual: Optional[NodoCatalogo]
    ) -> Generator[RegistroLibro, None, None]:
        if actual:
            yield from self._inorder_recursivo(actual.left)
            yield actual.data
            yield from self._inorder_recursivo(actual.right)

    def recorrer_preorder(self) -> Generator[RegistroLibro, None, None]:
        yield from self._preorder_recursivo(self.root)

    def _preorder_recursivo(
        self, actual: Optional[NodoCatalogo]
    ) -> Generator[RegistroLibro, None, None]:
        if actual:
            yield actual.data
            yield from self._preorder_recursivo(actual.left)
            yield from self._preorder_recursivo(actual.right)

    # ==================================================================
    # Persistencia (JSON)
    # ==================================================================

    def guardar_en_json(self, ruta_archivo: str) -> None:
        print(f"Guardando catálogo en '{ruta_archivo}'...")

        lista_datos = [libro.to_dict() for libro in self.recorrer_preorder()]

        os.makedirs(os.path.dirname(ruta_archivo), exist_ok=True)
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            json.dump(lista_datos, f, indent=4, ensure_ascii=False)

        print(f"Catálogo guardado correctamente ({self._size} títulos).")

    def cargar_desde_json(self, ruta_archivo: str) -> None:
        if not os.path.exists(ruta_archivo):
            print(f"El archivo '{ruta_archivo}' no existe. El catálogo se inicia vacío.")
            return

        print(f"Cargando catálogo desde '{ruta_archivo}'...")

        with open(ruta_archivo, "r", encoding="utf-8") as f:
            lista_datos = json.load(f)

        # Reiniciar árbol antes de insertar
        self.root = None
        self._size = 0

        for item in lista_datos:
            libro = RegistroLibro.from_dict(item)
            self.insertar(libro)

        print(f"Carga completada: {self._size} título(s) en el catálogo.")

    # ==================================================================
    # Visualización
    # ==================================================================

    def imprimir_arbol(self) -> None:
        if not self.root:
            print("El catálogo está vacío.")
        else:
            self._imprimir_recursivo(self.root, nivel=0, prefijo="Raíz: ")

    def _imprimir_recursivo(
        self, actual: Optional[NodoCatalogo], nivel: int, prefijo: str
    ) -> None:
        if actual is not None:
            sangria = "    " * nivel
            print(f"{sangria}{prefijo}[ISBN {actual.data.isbn}] '{actual.data.titulo}'")
            if actual.left or actual.right:
                if actual.left:
                    self._imprimir_recursivo(actual.left, nivel + 1, "Izq ▶ ")
                if actual.right:
                    self._imprimir_recursivo(actual.right, nivel + 1, "Der ▶ ")