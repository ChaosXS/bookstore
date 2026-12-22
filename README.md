# Bookstore

![Python](https://img.shields.io/badge/Python-7C3AED?style=for-the-badge&logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-7C3AED?style=for-the-badge&logo=django&logoColor=white) ![REST API](https://img.shields.io/badge/REST%20API-7C3AED?style=for-the-badge) ![SQLite](https://img.shields.io/badge/SQLite-7C3AED?style=for-the-badge&logo=sqlite&logoColor=white)


Projeto de estudo de uma API REST para cadastro de livros com Django e Django REST Framework. Esta versão apresenta uma implementação mais enxuta, centrada no recurso de livros.

## Recursos
- Modelo de livro com título, autor e data de criação.
- Serialização e operações CRUD por meio de um ModelViewSet.
- Rota `/api/v1/book/` e painel administrativo do Django.

## Tecnologias
Python, Django, Django REST Framework, SQLite e Poetry.

## Como executar
Na branch padrão `feature/add-drf`, consulte as versões declaradas em `pyproject.toml`. Com Python e Poetry compatíveis, instale as dependências com `poetry install --no-root`, execute `poetry run python manage.py migrate` e depois `poetry run python manage.py runserver`.

A rota principal da API é `http://127.0.0.1:8000/api/v1/book/`.

## Estrutura
- `book/models.py`: modelo de dados.
- `book/serializers.py`: serialização.
- `book/viewsets.py`: operações da API.
- `bookstore/urls.py`: roteamento.

## Testes e validação
Validado em 22/12/2026 com Python 3.14.11 e as dependências fixadas em `poetry.lock` (Django 6.1 e DRF 3.18.0). A verificação do Django, as migrações em banco de teste e os cinco testes de CRUD e validação passaram.

```bash
poetry run python manage.py check
poetry run python manage.py makemigrations --check --dry-run
poetry run python manage.py test
```

Projeto educacional; a API não possui autenticação e não deve ser publicada como serviço de produção sem configuração de segurança. Veja também a versão expandida [Bookstore API](https://github.com/ChaosXS/bookstore_clone).
