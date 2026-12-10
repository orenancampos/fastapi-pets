# Cadastro Pet

API da atividade de Desenvolvimento Web II. Um tutor pode ter vários pets. Cada pet deve pertencer a um tutor cadastrado.

| Tabela | Campos |
| --- | --- |
| tutor | id (chave primária), nome |
| pet | id (chave primária), nome, especie, tutor_id (chave estrangeira para tutor.id) |

## Executar

Instale as dependências com `python -m pip install -r requirements.txt` e inicie com `python -m uvicorn cadastro.api:app --reload`. Acesse o Swagger em `http://127.0.0.1:8000/docs`. A aplicação cria as tabelas na inicialização e usa SQLite localmente. No Fabroku, utiliza o PostgreSQL indicado em `DATABASE_URL`.

## Experimentar no Swagger

1. Cadastre um tutor em `POST /criartutor` com `{"nome":"Alex"}`.
2. Em `POST /criarpet`, envie `{"nome":"Nina","especie":"gato","tutor_id":1}`, substituindo o número pelo ID recebido.
3. Liste os cadastros em `GET /listartutores` e `GET /listarpets`.
4. Consulte cada registro em `GET /consultartutor/{id}` e `GET /consultarpet/{id}`.
