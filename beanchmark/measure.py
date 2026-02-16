import random
import time
import os
import sys
import string

# Permitir importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '')))

from src.model import Libro
from src.libros import ArbolLibros

# -----------------------
# Configuración
# -----------------------
RANGO_ISBN_INICIO = 10000
RANGO_ISBN_FIN = 99999
CANTIDAD_DATOS = 30000


# -----------------------
# Generador de libros falsos
# -----------------------
def generar_datos_falsos(n: int):
    print(f"Generando {n} libros aleatorios...")
    dataset = []

    start_gen = time.perf_counter()

    for _ in range(n):
        isbn = random.randint(RANGO_ISBN_INICIO, RANGO_ISBN_FIN)
        titulo = ''.join(random.choices(string.ascii_uppercase, k=6))
        autor = ''.join(random.choices(string.ascii_uppercase, k=4))

        libro = Libro(
            isbn=isbn,
            titulo=f"LIB-{titulo}",
            autor=f"AUTOR-{autor}"
        )

        dataset.append(libro)

    end_gen = time.perf_counter()
    print(f"Datos generados en {end_gen - start_gen:.4f} segundos.")
    return dataset


# -----------------------
# Búsqueda lineal
# -----------------------
def busqueda_lineal_lista(dataset: list[Libro], isbn: int):
    for libro in dataset:
        if libro.isbn == isbn:
            return libro
    return None


# -----------------------
# Benchmark principal
# -----------------------
def ejecutar_benchmark():

    print("\n" + "="*60)
    print("Iniciando Benchmark Biblioteca")
    print("="*60)

    # 1️⃣ Generar datos
    datos = generar_datos_falsos(CANTIDAD_DATOS)

    # Tomamos el último como objetivo (peor caso para lista)
    target = datos[-1].isbn
    print(f"\nISBN objetivo: {target}")

    # 2️⃣ Poblar el árbol
    print("\nPoblando el árbol binario...")
    arbol = ArbolLibros()

    start_load = time.perf_counter()

    for libro in datos:
        arbol.insertar(libro)

    end_load = time.perf_counter()
    print(f"Árbol poblado en {end_load - start_load:.4f} segundos.")

    print("\n" + "-"*30)
    print("Comparación Lista vs Árbol")
    print("-"*30)

    # 3️⃣ Búsqueda en lista
    print("\nBuscando en lista...")
    start_lista = time.perf_counter()
    resultado_lista = busqueda_lineal_lista(datos, target)
    end_lista = time.perf_counter()
    tiempo_lista = end_lista - start_lista
    print(f"Tiempo lista: {tiempo_lista:.10f} segundos")

    # 4️⃣ Búsqueda en árbol
    print("\nBuscando en árbol...")
    start_tree = time.perf_counter()
    resultado_tree = arbol.buscar(target)
    end_tree = time.perf_counter()
    tiempo_tree = end_tree - start_tree
    print(f"Tiempo árbol: {tiempo_tree:.10f} segundos")

    # 5️⃣ Resultados
    print("\n" + "="*60)
    print("RESULTADOS")
    print("="*60)

    if tiempo_tree > 0:
        diferencia = tiempo_lista / tiempo_tree
        print(f"El árbol fue {diferencia:.2f} veces más rápido que la lista.")
    else:
        print("Tiempo árbol extremadamente bajo (≈0).")

    print("="*60)


if __name__ == "__main__":
    ejecutar_benchmark()
