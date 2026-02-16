from src.libros import ArbolLibros
from src.model import Libro


def cargar_datos(arbol):
    """
    Inserta datos estratégicos para probar:
    - Eliminación hoja
    - Eliminación con un hijo
    - Eliminación con dos hijos
    """
    arbol.insertar(Libro(50, "Python Avanzado", "Autor A"))
    arbol.insertar(Libro(30, "Estructuras de Datos", "Autor B"))
    arbol.insertar(Libro(70, "Algoritmos", "Autor C"))
    arbol.insertar(Libro(20, "Bases de Datos", "Autor D"))
    arbol.insertar(Libro(40, "Redes", "Autor E"))
    arbol.insertar(Libro(60, "Inteligencia Artificial", "Autor F"))
    arbol.insertar(Libro(80, "Compiladores", "Autor G"))


def pruebas_eliminacion(arbol):

    print("\n--- Árbol inicial (Inorden) ---")
    arbol.inorden()

    # 🔹 PRUEBA 1: Eliminar hoja
    print("\n--- Eliminar 20 (Nodo hoja) ---")
    arbol.eliminar(20)
    arbol.inorden()

    # 🔹 PRUEBA 2: Eliminar nodo con un hijo
    print("\n--- Eliminar 30 (Nodo con un hijo) ---")
    arbol.eliminar(30)
    arbol.inorden()

    # 🔹 PRUEBA 3: Eliminar nodo con dos hijos
    print("\n--- Eliminar 70 (Nodo con dos hijos) ---")
    arbol.eliminar(70)
    arbol.inorden()

    # 🔹 PRUEBA 4: Buscar elemento eliminado
    print("\n--- Buscar ISBN 70 (Debe ser None) ---")
    resultado = arbol.buscar(70)
    print("Resultado:", resultado)

    # 🔹 PRUEBA 5: Buscar elemento existente
    print("\n--- Buscar ISBN 50 (Debe existir) ---")
    resultado = arbol.buscar(50)
    print("Resultado:", resultado)


def main():
    arbol = ArbolLibros()

    cargar_datos(arbol)
    pruebas_eliminacion(arbol)


if __name__ == "__main__":
    main()
