# Projeto FastAPI - POO em Python (Curso Alura)

Este projeto foi desenvolvido durante o curso de Programação Orientada a Objetos com Python da Alura. 
Ele consiste em uma API desenvolvida com **FastAPI** que consome dados externos de grandes redes de fast-food (como McDonald's, KFC e Burger King), organiza essas informações utilizando conceitos de Programação Orientada a Objetos e expõe endpoints para consulta e filtragem desses cardápios.

## Estrutura do Projeto

- `main.py`: Arquivo principal contendo a inicialização do FastAPI e as rotas/endpoints da API (`/api/hello` e `/api/restaurantes/`).
- `app.py`: Script auxiliar responsável por consumir a API externa de restaurantes e gerar os arquivos JSON locais de forma organizada.
- `requirements.txt`: Lista de dependências e bibliotecas do projeto para fácil instalação.
- `.gitignore`: Configuração para impedir o envio de arquivos desnecessários (como a pasta `venv` e caches) para o GitHub.

## Tecnologias Utilizadas
- Python 3.14
- Programação Orientada a Objetos (POO)
- FastAPI
- Uvicorn (Servidor ASGI)
- Pydantic (Validação de dados)

## Como rodar o projeto localmente

1. Clone o repositório:
    git clone https://github.com/pedromarquess1/api-restaurantes-fastapi.git

2. Crie e ative o ambiente virtual:
    python -m venv venv
    # No Windows: venv\Scripts\activate
    # No Mac/Linux: source venv/bin/activate

3. Instale as dependências:
    pip install -r requirements.txt

4. Rode o servidor:
    uvicorn main:app --reload
