from src.node import Nodo
from src.model import Libro

class ArbolLibros:
    def __init__(self):
        self.raiz = None

    def insertar(self, libro):
        if self.raiz is None:
            self.raiz = Nodo(libro)
        else:
            self._insertar_recursivo(self.raiz, libro)

    def _insertar_recursivo(self, nodo_actual, libro):
        if libro.isbn < nodo_actual.libro.isbn:
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = Nodo(libro)
            else:
                self._insertar_recursivo(nodo_actual.izquierda, libro)

        elif libro.isbn > nodo_actual.libro.isbn:
            if nodo_actual.derecha is None:
                nodo_actual.derecha = Nodo(libro)
            else:
                self._insertar_recursivo(nodo_actual.derecha, libro)

        else:
            print("ISBN duplicado. No se puede insertar.")


    def buscar(self, isbn):
        return self._buscar_recursivo(self.raiz, isbn)

    def _buscar_recursivo(self, nodo_actual, isbn):
        if nodo_actual is None:
            return None

        if isbn == nodo_actual.libro.isbn:
            return nodo_actual.libro

        elif isbn < nodo_actual.libro.isbn:
            return self._buscar_recursivo(nodo_actual.izquierda, isbn)

        else:
            return self._buscar_recursivo(nodo_actual.derecha, isbn)
        

    def inorden(self):
        self._inorden_recursivo(self.raiz)

    def _inorden_recursivo(self, nodo_actual):
        if nodo_actual is not None:
            self._inorden_recursivo(nodo_actual.izquierda)
            print(nodo_actual.libro)
            self._inorden_recursivo(nodo_actual.derecha)

    def eliminar(self, isbn):
        self.raiz = self._eliminar_recursivo(self.raiz, isbn)


    def _minimo(self, nodo):
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual
    

    def _eliminar_recursivo(self, nodo_actual, isbn):
        if nodo_actual is None:
            return nodo_actual

        # Buscar el nodo
        if isbn < nodo_actual.libro.isbn:
            nodo_actual.izquierda = self._eliminar_recursivo(
                nodo_actual.izquierda, isbn)

        elif isbn > nodo_actual.libro.isbn:
            nodo_actual.derecha = self._eliminar_recursivo(
                nodo_actual.derecha, isbn)

        else:
            # CASO 1: sin hijo izquierdo
            if nodo_actual.izquierda is None:
                return nodo_actual.derecha

            # CASO 2: sin hijo derecho
            elif nodo_actual.derecha is None:
                return nodo_actual.izquierda

            # CASO 3: dos hijos
            sucesor = self._minimo(nodo_actual.derecha)
            nodo_actual.libro = sucesor.libro
            nodo_actual.derecha = self._eliminar_recursivo(
                nodo_actual.derecha, sucesor.libro.isbn)

        return nodo_actual


    