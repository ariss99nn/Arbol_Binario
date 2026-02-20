import os
import random
import string
import sys
import time
from datetime import datetime

# Asegurar que el paquete src sea importable desde este subdirectorio
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.catalogo import ArbolCatalogo
from src.models import RegistroLibro

# ------------------------------------------------------------------
# Constantes del escenario
# ------------------------------------------------------------------
RANGO_ISBN_INICIO: int = 1_000_000
RANGO_ISBN_FIN: int = 9_999_999
CANTIDAD_REGISTROS: int = 50_000
GENEROS = ["Novela", "Ciencia", "Historia", "Filosofía", "Poesía", "Tecnología", "Arte"]


# ==================================================================
# Generación de datos
# ==================================================================

def generar_registros_aleatorios(n: int) -> list[RegistroLibro]:
    print(f"📦 Generando {n:,} registros aleatorios...")
    dataset: list[RegistroLibro] = []

    inicio = time.perf_counter()

    for _ in range(n):
        sufijo = "".join(random.choices(string.ascii_uppercase, k=5))
        dataset.append(
            RegistroLibro(
                isbn=random.randint(RANGO_ISBN_INICIO, RANGO_ISBN_FIN),
                titulo=f"LIBRO-{sufijo}",
                autor=f"AUTOR-{sufijo}",
                genero=random.choice(GENEROS),
                ejemplares=random.randint(1, 20),
                fecha_adquisicion=datetime.now(),
                seccion=f"Sala {random.choice('ABCDE')} - Estante {random.randint(1, 30)}",
            )
        )

    fin = time.perf_counter()
    print(f"Generados en {fin - inicio:.4f} s")
    return dataset


# ==================================================================
# Búsqueda lineal (baseline)
# ==================================================================

def busqueda_lineal(dataset: list[RegistroLibro], isbn: int) -> RegistroLibro | None:
    for libro in dataset:
        if libro.isbn == isbn:
            return libro
    return None


# ==================================================================
# Ejecución del benchmark
# ==================================================================

def ejecutar_benchmark() -> None:
    print("\n" + "=" * 60)
    print("  ⚡  BENCHMARK: Lista lineal vs. Árbol BST")
    print("=" * 60)

    # Paso 1 — Generar datos
    datos = generar_registros_aleatorios(CANTIDAD_REGISTROS)
    isbn_objetivo = datos[-1].isbn
    print(f"\n🎯 ISBN objetivo: {isbn_objetivo} (último de la lista → peor caso para búsqueda lineal)")

    # Paso 2 — Poblar el árbol BST
    print("\n🌳 Insertando registros en el árbol BST...")
    catalogo = ArbolCatalogo()
    inicio_carga = time.perf_counter()
    for libro in datos:
        catalogo.insertar(libro)
    fin_carga = time.perf_counter()
    print(f"   ✅ Árbol poblado en {fin_carga - inicio_carga:.4f} s")
    print(f"   📊 Nodos únicos en el árbol: {catalogo.size:,}")

    # Paso 3 — Búsqueda lineal
    print("\n" + "-" * 40)
    print("🔍 Búsqueda lineal en lista...")
    inicio_lista = time.perf_counter()
    resultado_lista = busqueda_lineal(datos, isbn_objetivo)
    fin_lista = time.perf_counter()
    tiempo_lista = fin_lista - inicio_lista
    print(f"   Completada en {tiempo_lista:.10f} s | Encontrado: {resultado_lista is not None}")

    # Paso 4 — Búsqueda en árbol BST
    print("\n🔍 Búsqueda en árbol BST...")
    inicio_arbol = time.perf_counter()
    resultado_arbol = catalogo.buscar(isbn_objetivo)
    fin_arbol = time.perf_counter()
    tiempo_arbol = fin_arbol - inicio_arbol
    print(f"   Completada en {tiempo_arbol:.10f} s | Encontrado: {resultado_arbol is not None}")

    # Paso 5 — Resultados comparativos
    print("\n" + "=" * 60)
    print("📈 RESULTADOS")
    print("=" * 60)
    print(f"  Lista (lineal) : {tiempo_lista:.10f} s")
    print(f"  Árbol (BST)    : {tiempo_arbol:.10f} s")

    if tiempo_arbol > 0:
        factor = tiempo_lista / tiempo_arbol
        print(f"\n El árbol BST fue {factor:.2f}× más rápido que la búsqueda lineal.")
    else:
        print("\n  🏆 El árbol BST completó la búsqueda en tiempo inmensurable (≈ 0 s).")

    print("=" * 60 + "\n")


if __name__ == "__main__":
    ejecutar_benchmark()