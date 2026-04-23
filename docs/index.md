
# 🚗 Fast Car API

API REST desenvolvida com **FastAPI** para gerenciamento de carros.
Este projeto foi criado com o objetivo de  **estudar desenvolvimento de APIs modernas em Python** , utilizando boas práticas como separação de camadas, validação de dados e versionamento de banco.

---

# 📚 Tecnologias Utilizadas

| Tecnologia | Descrição                               |
| ---------- | ----------------------------------------- |
| FastAPI    | Framework moderno para criação de APIs  |
| SQLAlchemy | ORM para comunicação com banco de dados |
| Pydantic   | Validação e serialização de dados     |
| Alembic    | Controle de migrations do banco           |
| SQLite     | Banco de dados utilizado                  |
| Ruff       | Linter e formatador de código            |
| Taskipy    | Automação de tarefas                    |
| MkDocs     | Geração da documentação               |

---

# 📁 Estrutura do Projeto

```
.
├── docs
│   └── index.md
│
├── fast_car_api
│   ├── __init__.py
│   ├── app.py
│   ├── database.py
│   ├── models.py
│   ├── routers.py
│   └── schemas.py
│
├── migrations
├── tests
├── cars.db
├── alembic.ini
├── mkdocs.yml
├── pyproject.toml
└── requirements.txt
```

### Descrição das pastas

| Pasta        | Descrição                               |
| ------------ | ----------------------------------------- |
| docs         | Documentação do projeto                 |
| fast_car_api | Código principal da aplicação          |
| migrations   | Controle de versões do banco com Alembic |
| tests        | Testes automatizados                      |
| cars.db      | Banco de dados SQLite                     |

---

# ⚙️ Configuração do Ambiente

## Criar ambiente virtual

```
python -m venv .venv
```

## Ativar ambiente virtual

Linux / Mac

```
source .venv/bin/activate
```

Windows

```
.venv\Scripts\activate
```

---

## Instalar dependências

```
pip install -r requirements.txt
```

---

# ⚡ Atalhos do Projeto (Taskipy)

Este projeto utiliza **Taskipy** para facilitar a execução de tarefas durante o desenvolvimento.

Configuração presente no arquivo `pyproject.toml`.

```
[tool.taskipy.tasks]
lint = 'ruff check'
lint_fix = 'ruff check --fix'
format = 'ruff format'
run = 'fastapi dev fast_car_api/app.py'
docs = 'mkdocs serve -a 127.0.0.1:8001'
```

---

## Comandos disponíveis

| Comando       | Descrição                   |
| ------------- | ----------------------------- |
| task run      | Executa a API                 |
| task docs     | Executa a documentação      |
| task lint     | Verifica erros no código     |
| task lint_fix | Corrige erros automaticamente |
| task format   | Formata o código             |

---

## Executar a API

```
task run
```

A API ficará disponível em:

```
http://127.0.0.1:8000
```

---

## Executar a documentação

```
task docs
```

A documentação ficará disponível em:

```
http://127.0.0.1:8001
```

---

# 📖 Documentação Automática

O FastAPI gera automaticamente duas interfaces de documentação.

### Swagger UI

```
http://localhost:8000/docs
```

### ReDoc

```
http://localhost:8000/redoc
```

---

# 🚘 Endpoints da API

Base URL da API:

```
/api/v1/cars
```

---

# 📋 Tabela de Endpoints

| Método | Endpoint                  | Descrição                         | Status Code |
| ------- | ------------------------- | ----------------------------------- | ----------- |
| POST    | `/api/v1/cars/`         | Cria um novo carro                  | 201         |
| GET     | `/api/v1/cars/`         | Lista todos os carros               | 200         |
| GET     | `/api/v1/cars/{car_id}` | Retorna um carro específico        | 200         |
| PUT     | `/api/v1/cars/{car_id}` | Atualiza todos os dados de um carro | 201         |
| PATCH   | `/api/v1/cars/{car_id}` | Atualiza parcialmente um carro      | 201         |
| DELETE  | `/api/v1/cars/{car_id}` | Remove um carro                     | 204         |

---

# 📌 Criar carro

### Endpoint

```
POST /api/v1/cars
```

### Body

```json
{
  "brand": "Toyota",
  "model": "Corolla",
  "year": 2022
}
```

### Resposta

```json
{
  "id": 1,
  "brand": "Toyota",
  "model": "Corolla",
  "year": 2022
}
```

Status code

```
201 CREATED
```

---

# 📌 Listar carros

### Endpoint

```
GET /api/v1/cars
```

### Parâmetros de consulta

| Parâmetro | Tipo    | Descrição                       | Padrão |
| ---------- | ------- | --------------------------------- | ------- |
| offset     | integer | Quantidade de registros ignorados | 0       |
| limit      | integer | Limite de registros retornados    | 100     |

### Exemplo

```
GET /api/v1/cars?offset=0&limit=10
```

### Resposta

```json
{
  "cars": [
    {
      "id": 1,
      "brand": "Toyota",
      "model": "Corolla",
      "year": 2022
    }
  ]
}
```

---

# 📌 Buscar carro por ID

### Endpoint

```
GET /api/v1/cars/{car_id}
```

### Exemplo

```
GET /api/v1/cars/1
```

### Resposta

```json
{
  "id": 1,
  "brand": "Toyota",
  "model": "Corolla",
  "year": 2022
}
```

---

# 📌 Atualizar carro

Atualiza todos os dados de um carro.

```
PUT /api/v1/cars/{car_id}
```

### Body

```json
{
  "brand": "Honda",
  "model": "Civic",
  "year": 2023
}
```

---

# 📌 Atualização parcial

Atualiza apenas os campos enviados.

```
PATCH /api/v1/cars/{car_id}
```

### Exemplo

```json
{
  "model": "Corolla Cross"
}
```

---

# 📌 Deletar carro

```
DELETE /api/v1/cars/{car_id}
```

Resposta

```
204 NO CONTENT
```

---

# ❌ Tratamento de Erros

Caso um carro não seja encontrado:

```json
{
  "detail": "Car not found"
}
```

| Status Code | Descrição                        |
| ----------- | ---------------------------------- |
| 404         | Carro não encontrado              |
| 422         | Dados inválidos enviados para API |

---

# 🗄️ Banco de Dados

O projeto utiliza  **SQLite** .

Arquivo do banco:

```
cars.db
```

O controle de versões do banco é feito utilizando **Alembic** através da pasta:

```
migrations/
```

---

# 🧪 Testes

Os testes automatizados ficam na pasta:

```
tests/
```

Eles garantem que os endpoints da API funcionem corretamente.

---

# 🎯 Objetivo do Projeto

Este projeto foi desenvolvido para praticar:

* desenvolvimento de **APIs REST**
* uso do **FastAPI**
* modelagem com **SQLAlchemy**
* validação com **Pydantic**
* versionamento de banco com **Alembic**
* documentação com **MkDocs**

---

# 👨‍💻 Autor

Daniel Galvão

Projeto desenvolvido para estudo de  **desenvolvimento backend com Python e FastAPI** .
