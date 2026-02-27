from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from app.services import produto_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/produtos", response_class=HTMLResponse)
async def listar_produtos(request: Request):
    produtos = produto_service.list_produtos()

    return templates.TemplateResponse(
        "produtos/lista.html",
        {
            "request": request,
            "produtos": produtos,
        },
    )

@router.get("/produtos/novo", response_class=HTMLResponse)
async def form_novo_produto(request: Request):
    return templates.TemplateResponse(
        "produtos/form.html",
        {
            "request": request,
            "produto": None
        }
    )

@router.get("/produtos/{id}/editar", response_class=HTMLResponse)
async def editar_form(id: int, request: Request):

    produto = produto_service.get_produto_by_id(id)

    return templates.TemplateResponse(
        "produtos/form.html",
        {
            "request": request,
            "produto": produto
        }
    )

@router.post("/produtos/{id}")
async def atualizar(
    id: int,
    nome: str = Form(...),
    descricao: str = Form(...),
    preco: float = Form(...)
):
    produto_service.update_produto(id, nome, descricao, preco)

    return RedirectResponse(
        "/produtos",
        status_code=303
    )

@router.post("/produtos/{id}/delete")
async def deletar(id: int):
    produto_service.delete_produto(id)

    return RedirectResponse(
        "/produtos",
        status_code=303
    )

@router.post("/produtos")
async def criar_produto(
    nome: str = Form(...),
    descricao: str = Form(...),
    preco: float = Form(...)
):
    produto_service.create_produto(nome, preco, descricao)
    return RedirectResponse(
        url="/produtos",
        status_code=303
    )