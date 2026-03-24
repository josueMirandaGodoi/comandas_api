from pydantic import BaseModel

class Produto(BaseModel):
    id_produto: int | None = None
    nome: str
    preco: float
    foto: str