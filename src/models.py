from dataclasses import dataclass
from datetime import datetime


@dataclass
class RegistroLibro:
    isbn: int
    titulo: str
    autor: str
    genero: str
    ejemplares: int
    fecha_adquisicion: datetime
    seccion: str

    # ------------------------------------------------------------------
    # Serialización
    # ------------------------------------------------------------------

    def to_dict(self) -> dict:
        return {
            "isbn": self.isbn,
            "titulo": self.titulo,
            "autor": self.autor,
            "genero": self.genero,
            "ejemplares": self.ejemplares,
            "fecha_adquisicion": self.fecha_adquisicion.isoformat(),
            "seccion": self.seccion,
        }

    @staticmethod
    def from_dict(data: dict) -> "RegistroLibro":
        return RegistroLibro(
            isbn=data["isbn"],
            titulo=data["titulo"],
            autor=data["autor"],
            genero=data["genero"],
            ejemplares=data["ejemplares"],
            fecha_adquisicion=datetime.fromisoformat(data["fecha_adquisicion"]),
            seccion=data["seccion"],
        )

    def __repr__(self) -> str:
        return (
            f"[ISBN {self.isbn}] '{self.titulo}' — {self.autor} "
            f"| Ejemplares: {self.ejemplares} | Sección: {self.seccion}"
        )