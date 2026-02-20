from datetime import datetime
from src.models import RegistroLibro
from src.catalogo import ArbolCatalogo

# Ruta del archivo de persistencia
RUTA_JSON = "data/catalogo.json"


def run() -> None:
    print("=" * 60)
    print("SISTEMA DE CATÁLOGO DE BIBLIOTECA")
    print("=" * 60)

    catalogo = ArbolCatalogo()
    catalogo.cargar_desde_json(RUTA_JSON)

    # ------------------------------------------------------------------
    # Carga inicial si el catálogo está vacío
    # ------------------------------------------------------------------
    if catalogo.size == 0:
        print("\nPrimera ejecución: cargando libros de muestra...\n")

        libros_muestra = [
            RegistroLibro(9780061965487, "Cien años de soledad",    "Gabriel García Márquez", "Novela",    3, datetime.now(), "Sala A - Estante 1"),
            RegistroLibro(9780374528379, "El nombre de la rosa",    "Umberto Eco",            "Misterio",  2, datetime.now(), "Sala B - Estante 4"),
            RegistroLibro(9780316769174, "El cazador oculto",       "J.D. Salinger",          "Novela",    4, datetime.now(), "Sala A - Estante 2"),
            RegistroLibro(9780060850524, "Brave New World",         "Aldous Huxley",          "Distopía",  1, datetime.now(), "Sala C - Estante 7"),
            RegistroLibro(9780141187761, "1984",                    "George Orwell",          "Distopía",  5, datetime.now(), "Sala C - Estante 7"),
            RegistroLibro(9780743273565, "El gran Gatsby",          "F. Scott Fitzgerald",    "Novela",    2, datetime.now(), "Sala A - Estante 3"),
            RegistroLibro(9780385333481, "Crimen y castigo",        "Fyodor Dostoevski",      "Clásico",   3, datetime.now(), "Sala D - Estante 1"),
        ]

        for libro in libros_muestra:
            catalogo.insertar(libro)

    # ------------------------------------------------------------------
    # Demostración de operaciones
    # ------------------------------------------------------------------
    print(f"\nTotal de títulos en el catálogo: {catalogo.size}")

    # Listado ordenado por ISBN
    print("\n" + "-" * 60)
    print("Catálogo ordenado por ISBN (recorrido inorder):")
    print("-" * 60)
    for libro in catalogo.recorrer_inorder():
        print(f"  {libro}")

    # Búsqueda de un libro existente
    isbn_busqueda = 9780141187761
    print(f"\nBuscando ISBN {isbn_busqueda}...")
    resultado = catalogo.buscar(isbn_busqueda)
    if resultado:
        print(f"Encontrado: {resultado}")
    else:
        print("No encontrado.")

    # Búsqueda de un ISBN que no existe
    isbn_falso = 9999999999999
    print(f"\nBuscando ISBN {isbn_falso} (no existe)...")
    resultado = catalogo.buscar(isbn_falso)
    print(f"  {'Encontrado: ' + str(resultado) if resultado else 'No encontrado (comportamiento esperado).'}")

    # Visualización de la estructura del árbol
    print("\n" + "-" * 60)
    print("Estructura del árbol:")
    print("-" * 60)
    catalogo.imprimir_arbol()

    # ------------------------------------------------------------------
    # Persistencia
    # ------------------------------------------------------------------
    print()
    catalogo.guardar_en_json(RUTA_JSON)
    print("\nPrograma finalizado correctamente.")


if __name__ == "__main__":
    run()