from fastapi import APIRouter
from schemas.livro_schema import Livro
from services.livro_service import *

router = APIRouter()

#GET - ALL LIVROS
@router.get("/livros")
def list_livros():
    return get_all_livros_service()

#POST - CREATE LIVRO
@router.post("/livros")
def create_livro(livro: Livro):
    return create_livro_service(livro)

#GET - LIVRO BY ID
@router.get("/livros/{livro_id}")
def get_livro(livro_id: str):
    return get_livro_by_id_service(livro_id)

#UPDATE
@router.put("/livros/{livro_id}")
def update_livro(livro_id: str, livro: Livro):
    return update_livro_service(livro_id, livro)

#DELETE
@router.delete("/livros/{livro_id}")
def delete_livro(livro_id: str):
    return delete_livro_service(livro_id)
