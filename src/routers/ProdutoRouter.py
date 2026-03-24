from fastapi import APIRouter
from domain.entities.ProdutoSchema import Produto

router = APIRouter()

# Criar as rotas/endpoints: GET, POST, PUT, DELETE

@router.get("/produto/", tags=["Produto"], status_code=200)
async def get_produto():
    return {"msg": "produto get todos executado"}

@router.get("/produto/{id}", tags=["Produto"], status_code=200)
async def get_produto(id: int):
    return {"msg": "produto get um executado"}

@router.post("/produto/", tags=["Produto"], status_code=200)
async def post_produto(corpo: Produto):
    return {"msg": "produto post executado", "nome": corpo.nome, "cpf": corpo.cpf, "telefone": corpo.telefone}

@router.put("/produto/{id}", tags=["Produto"], status_code=200)
async def put_produto(id: int, corpo: Produto):
    return {"msg": "produto put executado", "id":id, "nome": corpo.nome, "cpf": corpo.cpf, "telefone": corpo.telefone}

@router.delete("/produto/{id}", tags=["Produto"], status_code=200)
async def delete_produto(id: int):
    return {"msg": "produto delete executado", "id":id}
