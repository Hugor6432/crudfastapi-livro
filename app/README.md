# CRUD de Livros - FastAPI + MongoDB + Docker

Aplicação backend com operações CRUD para gerenciamento de livros,
utilizando FastAPI, MongoDB e Docker com arquitetura modular.

## Como rodar

1. Suba o MongoDB com Docker:
```
docker-compose up -d
```

2. Instale as dependências:
```
pip install -r requirements.txt
```

3. Rode a aplicação:
```
uvicorn main:app --reload
```

4. Acesse a documentação automática:
```
http://127.0.0.1:8000/docs
```

## Rotas disponíveis

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /livros | Lista todos os livros |
| POST | /livros | Cria um novo livro |
| GET | /livros/{id} | Busca livro por ID |
| PUT | /livros/{id} | Atualiza um livro |
| DELETE | /livros/{id} | Remove um livro |

## Schema do Livro

```json
{
  "titulo": "string",
  "autor": "string",
  "ano": 0,
  "genero": "string"
}
```
