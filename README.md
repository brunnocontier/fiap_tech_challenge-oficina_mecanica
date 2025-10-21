# Oficina Mecânica - FIAP Tech Challenge

## 📝 Descrição
Sistema de gerenciamento para oficina mecânica desenvolvido como parte do Tech Challenge da FIAP.

## 🚀 Funcionalidades Principais
- Gestão de clientes
- Controle de ordens de serviço
- Gerenciamento de peças e estoque
- Acompanhamento de serviços

## 📋 Pré-requisitos

- [Python](https://www.python.org/) 3.10 ou superior
- [Docker](https://www.docker.com/products/docker-desktop/) e Docker Compose
- [Git](https://git-scm.com/)

## 🔧 Configuração do Ambiente

### Clonando o repositório

```bash
git clone https://github.com/Juanlimalf/fiap_tech_challenge-oficina_mecanica.git
cd fiap_tech_challenge-oficina_mecanica
```

### Configuração do arquivo .env

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# Configurações do Banco de Dados
DB_DRIVER=postgresql+psycopg
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=oficina_mecanica

# Configurações JWT
JWT_SECRET_KEY=sua_chave_secreta_aqui
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
```

## 🐳 Executando com Docker

O modo mais simples de executar o projeto é utilizando o Docker Compose:

```bash
docker-compose up -d
```

O serviço estará disponível em: http://localhost:9999

Para verificar os logs:

```bash
docker-compose logs -f backend
```

Para parar os serviços:

```bash
docker-compose down
```

## 🛠️ Executando localmente (Desenvolvimento)

### Criando um ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python -m venv venv
source venv/bin/activate
```

### Instalando dependências

```bash
pip install -r requirements.txt
```

### Executando o servidor

```bash
uvicorn app.main:app --reload --port 9999
```

## 🗃️ Gerenciamento do Banco de Dados (Alembic)

O projeto utiliza [Alembic](https://alembic.sqlalchemy.org/) para migrações do banco de dados.

### Inicializando o banco de dados

```bash
# Executar todas as migrações pendentes
alembic upgrade head
```

### Criando uma nova migração

```bash
# Após alterar os modelos, gerar uma nova migração
alembic revision --autogenerate -m "Descrição da alteração"

# Aplicar a nova migração
alembic upgrade head
```

### Revertendo migrações

```bash
# Reverter para a versão anterior
alembic downgrade -1

# Reverter para uma versão específica
alembic downgrade <revision_id>
```

## 📚 Documentação da API

Após iniciar o servidor, a documentação da API estará disponível em:

- Swagger UI: http://localhost:9999/docs
- ReDoc: http://localhost:9999/redoc

## ✅ Testes

```bash
# Executar testes
pytest

# Executar testes com cobertura
pytest --cov=app
```

