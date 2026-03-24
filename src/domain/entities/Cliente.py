from pydantic import BaseModel

class Cliente(BaseModel):
    id_cliente: int | None = None
    nome: str
    cpf: str
    telefone: str