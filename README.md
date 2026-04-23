# 🚗 Fast Car API

API REST desenvolvida com **FastAPI** para gerenciamento de carros.

Este projeto foi criado com o objetivo de estudar **desenvolvimento de APIs modernas em Python**, utilizando FastAPI, SQLAlchemy e boas práticas de backend.

---

# 📊 Status do Projeto

![Python](https://img.shields.io/badge/python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-framework-green)
![License](https://img.shields.io/badge/license-MIT-blue)

---

# 📚 Tecnologias Utilizadas

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* Alembic
* SQLite
* Ruff
* Taskipy
* MkDocs

---

# 📁 Estrutura do Projeto

```
fast-car-api
│
├── docs
│   └── index.md
│
├── fast_car_api
│   ├── app.py
│   ├── database.py
│   ├── models.py
│   ├── routers.py
│   └── schemas.py
│
├── migrations
├── tests
│
├── mkdocs.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

# ⚙️ Instalação

Clone o repositório

```bash
git clone https://github.com/seuusuario/fast-car-api.git
```

Entre na pasta

```bash
cd fast-car-api
```

Crie o ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente

Linux / Mac

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

---

# ▶️ Executar a API

```bash
task run
```

A API estará disponível em:

```
http://127.0.0.1:8000
```

---

# 📖 Documentação

Para iniciar a documentação:

```bash
task docs
```

Acesse:

```
http://127.0.0.1:8001
```

---

# 🔎 Documentação automática da API

FastAPI gera automaticamente duas interfaces:

Swagger

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# 🚘 Endpoints principais

| Método | Endpoint          | Descrição              |
| ------ | ----------------- | ---------------------- |
| POST   | /api/v1/cars      | Criar carro            |
| GET    | /api/v1/cars      | Listar carros          |
| GET    | /api/v1/cars/{id} | Buscar carro           |
| PUT    | /api/v1/cars/{id} | Atualizar carro        |
| PATCH  | /api/v1/cars/{id} | Atualizar parcialmente |
| DELETE | /api/v1/cars/{id} | Remover carro          |

---

# 🧪 Testes

Os testes ficam na pasta:

```
tests/
```

Para rodar os testes:

```bash
pytest
```

---

# 🎯 Objetivo do Projeto

Este projeto foi criado para praticar:

* desenvolvimento de **APIs REST**
* uso do **FastAPI**
* modelagem com **SQLAlchemy**
* validação com **Pydantic**
* documentação com **MkDocs**

---

# 👨‍💻 Autor

Daniel Galvão

Projeto desenvolvido para estudo de **desenvolvimento backend com Python**.
