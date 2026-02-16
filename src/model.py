class Libro:
    def __init__(self, isbn, titulo, autor, disponible=True):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.disponible = disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"ISBN: {self.isbn} | {self.titulo} - {self.autor} | {estado}"