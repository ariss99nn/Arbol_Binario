from typing import Optional
from .models import RegistroLibro


class NodoCatalogo:
    def __init__(self, data: RegistroLibro) -> None:
        self.data: RegistroLibro = data
        self.left: Optional["NodoCatalogo"] = None   # ISBN menor
        self.right: Optional["NodoCatalogo"] = None  # ISBN mayor

    def __repr__(self) -> str:
        return f"NodoCatalogo(isbn={self.data.isbn}, titulo='{self.data.titulo}')"