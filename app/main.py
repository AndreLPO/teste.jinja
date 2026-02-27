from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.routers import produtos
from app.services import produto_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    produto_service.init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(produtos.router)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse("/produtos")