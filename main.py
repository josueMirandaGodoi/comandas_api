from contextlib import asynccontextmanager

from fastapi import FastAPI, status
import uvicorn

from src.routers import FuncionarioRouter, ClienteRouter, ProdutoRouter
from src.infra import database
from settings import HOST, PORT, RELOAD


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("API has started")
    await database.cria_tabelas()
    yield
    print("API is shutting down")


app = FastAPI(
    title="API Comandas",
    lifespan=lifespan
)


@app.get("/", tags=["Root"], status_code=status.HTTP_200_OK)
async def root():
    return {
        "msg": "API funcionando",
        "docs": "/docs",
        "redoc": "/redoc"
    }


app.include_router(FuncionarioRouter.router)
app.include_router(ClienteRouter.router)
app.include_router(ProdutoRouter.router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=HOST,
        port=int(PORT),
        reload=RELOAD
    )