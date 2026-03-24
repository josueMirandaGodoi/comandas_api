from fastapi import FastAPI
from settings import HOST, PORT, RELOAD
import uvicorn

from fastapi import FastAPI

from src.routers.FuncionarioRouter import router as funcionario_router
from src.routers.ClienteRouter import router as cliente_router
from src.routers.ProdutoRouter import router as produto_router

app = FastAPI()


from fastapi import FastAPI

app = FastAPI()

# @app.get("/")
# def root():
#     return {"detail": "API OK"}

app.include_router(funcionario_router)
app.include_router(cliente_router)
app.include_router(produto_router)

if __name__ == "__main__":
    uvicorn.run('main:app', host=HOST, port=int(PORT), reload=RELOAD)

# rota padrão
@app.get("/", tags=["Root"], status_code=200)
def root():
    return {"detail":"API Pastelaria", "Swagger UI": "http://127.0.0.1:8000/docs", "ReDoc": "http://127.0.0.1:8000/redoc" }

