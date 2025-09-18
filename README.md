# 📚 Livraria Backend

API REST da **Livraria Online**, desenvolvida em **Django + Django REST Framework**, com autenticação JWT e integração com Google Books API.

---

## 🚀 Tecnologias

- Python 3.12+
- Django 5+
- Django REST Framework
- PostgreSQL
- SimpleJWT (autenticação com tokens)

---

## ⚙️ Instalação

### 1. Clonar o projeto

```bash
git clone https://github.com/seu-usuario/livraria-backend.git
cd livraria-backend
```

### 2. Criar e ativar ambiente virtual

No **Windows (PowerShell)**:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

No **Linux/Mac (bash/zsh)**:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Criar banco no PostgreSQL

Abra o **psql** e rode:

```sql
CREATE DATABASE livraria_db;
CREATE USER livraria_user WITH PASSWORD 'livraria_pass';
ALTER ROLE livraria_user SET client_encoding TO 'utf8';
ALTER ROLE livraria_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE livraria_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE livraria_db TO livraria_user;
```

### 5. Configurar variáveis de ambiente

Copie o arquivo de exemplo:

```bash
cp .env.example .env
```

Edite o `.env` com suas credenciais do banco:

```
SECRET_KEY=uma_chave_segura_aqui
DEBUG=True

DB_NAME=livraria_db
DB_USER=livraria_user
DB_PASSWORD=livraria_pass
DB_HOST=localhost
DB_PORT=5432
```

### 6. Aplicar migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Criar superusuário

```bash
python manage.py createsuperuser
```

### 8. Rodar servidor

```bash
python manage.py runserver
```

A API estará disponível em:
👉 [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/)

---

## 🔑 Endpoints principais

### Autenticação

- `POST /api/auth/register/` → registrar novo usuário
- `POST /api/auth/token/` → login (retorna access + refresh token)
- `POST /api/auth/token/refresh/` → renovar token
- `GET /api/auth/me/` → dados do usuário logado
- `PUT /api/auth/me/` → editar perfil

### Livros

- `GET /api/books/` → listar livros
- `POST /api/books/import_google/` → importar livros do Google Books (enviar `{ "q": "harry potter" }` no body)

### Pedidos

- `GET /api/orders/` → listar pedidos do usuário
- `POST /api/orders/` → criar pedido
