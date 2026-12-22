# Bookstore

Projeto de estudo de uma API REST para cadastro de livros com Django e Django REST Framework. Esta versão apresenta uma implementação mais enxuta, centrada no recurso de livros.

## Recursos
- Modelo de livro com título, autor e data de criação.
- Serialização e operações CRUD por meio de um ModelViewSet.
- Rota `/api/v1/book/` e painel administrativo do Django.

## Tecnologias
Python, Django, Django REST Framework, SQLite e Poetry.

## Como executar
Na branch padrão `feature/add-drf`, consulte as versões declaradas em `pyproject.toml`. Com Python e Poetry compatíveis, instale as dependências com `poetry install`, execute `poetry run python manage.py migrate` e depois `poetry run python manage.py runserver`.

A rota principal da API é `http://127.0.0.1:8000/api/v1/book/`.

## Estrutura
- `book/models.py`: modelo de dados.
- `book/serializers.py`: serialização.
- `book/viewsets.py`: operações da API.
- `bookstore/urls.py`: roteamento.

Projeto educacional; o ambiente e as versões das dependências ainda precisam ser validados. Veja também a versão expandida [Bookstore API](https://github.com/ChaosXS/bookstore_clone).
