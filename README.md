# Lead Management API

API RESTful para gerenciamento de leads com integração externa, desenvolvida com FastAPI, MongoDB e arquitetura hexagonal.

## Arquitetura

O projeto segue os princípios de **Clean Architecture** e **Hexagonal Architecture** (Ports and Adapters), garantindo separação de responsabilidades, baixo acoplamento e alta testabilidade.

### Estrutura de Camadas

```
app/
├── domain/          # Entidades e interfaces (regras de negócio puras)
├── application/     # Casos de uso e lógica de aplicação
├── infrastructure/  # Implementações concretas (MongoDB, APIs externas)
├── presentation/    # Camada de apresentação (FastAPI routes)
└── core/           # Configurações e exceções compartilhadas
```

### Princípios Aplicados

- **SOLID**: Inversão de dependência com interfaces de repositório, responsabilidade única por classe
- **Separation of Concerns**: Cada camada tem responsabilidade bem definida
- **Dependency Inversion**: Camadas internas não conhecem implementações externas
- **Clean Code**: Código autoexplicativo, sem comentários desnecessários

## Comportamento da Integração Externa

Durante a criação de um lead, o sistema consulta a API `https://dummyjson.com/users/1` para obter o campo `birthDate`.

**Em caso de falha na API externa:**
- O sistema define `birth_date = null`
- A criação do lead prossegue normalmente
- Isso garante disponibilidade mesmo quando dependências externas falham

## Requisitos

- Docker e Docker Compose
- Ou: Python 3.11+ e MongoDB local

## Como Executar

### Opção 1: Script Automático (Recomendado) 🚀

**Windows:**
Clique duas vezes em `start_api.bat` ou rode no terminal:
```bash
.\start_api.bat
```

**Linux / Mac:**
```bash
./start_api.sh
```

Isso fará tudo automaticamente: parada de containers antigos, build, start e abrirá a documentação no navegador.

### Opção 2: Docker Manual

```bash
docker-compose up --build
```

A API estará disponível em `http://localhost:8000`

### Opção 2: Execução Local

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Configure as variáveis de ambiente (copie `.env.example` para `.env`):
```bash
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=leads_db
DUMMYJSON_API_URL=https://dummyjson.com
API_TIMEOUT=10
```

3. Inicie o MongoDB localmente na porta 27017

4. Execute a aplicação:
```bash
uvicorn app.main:app --reload
```

## Endpoints

### POST /leads
Cria um novo lead com integração externa para obter data de nascimento.

**Request:**
```json
{
  "name": "João Silva",
  "email": "joao@example.com",
  "phone": "+5511999999999"
}
```

**Response (201 Created):**
```json
{
  "id": "65abc123def456789",
  "name": "João Silva",
  "email": "joao@example.com",
  "phone": "+5511999999999",
  "birth_date": "1998-02-05"
}
```

### GET /leads
Lista todos os leads cadastrados.

**Response (200 OK):**
```json
[
  {
    "id": "65abc123def456789",
    "name": "João Silva",
    "email": "joao@example.com",
    "phone": "+5511999999999",
    "birth_date": "1998-02-05"
  }
]
```

### GET /leads/{id}
Retorna um lead específico por ID.

**Response (200 OK):**
```json
{
  "id": "65abc123def456789",
  "name": "João Silva",
  "email": "joao@example.com",
  "phone": "+5511999999999",
  "birth_date": "1998-02-05"
}
```

**Response (404 Not Found):**
```json
{
  "detail": "Lead with id 65abc123def456789 not found"
}
```

## Testes

O projeto inclui testes unitários e de integração com cobertura mínima de 80%.

### Opção 1: Script Automático (Recomendado) 🧪

**Windows:**
Clique duas vezes em `run_tests.bat` ou rode no terminal:
```bash
.\run_tests.bat
```

**Linux / Mac:**
```bash
./run_tests.sh
```

### Opção 2: Manualmente via Pytest

**Instalar dependências de desenvolvimento:**
```bash
pip install -r requirements-dev.txt
```

**Executar todos os testes:**
```bash
pytest
```

**Executar com relatório de cobertura:**
```bash
pytest --cov=app --cov-report=html
```

**Executar apenas testes unitários:**
```bash
pytest tests/unit/
```

**Executar apenas testes de integração:**
```bash
pytest tests/integration/
```

### Estrutura de Testes

```
tests/
├── unit/
│   ├── test_lead_model.py          # Testes do modelo de domínio
│   ├── test_lead_service.py        # Testes da camada de aplicação
│   └── test_dummyjson_client.py    # Testes do cliente externo
└── integration/
    └── test_api.py                 # Testes dos endpoints da API
```

### Cobertura de Testes

- **Domain Layer**: 100% - Testes do modelo Lead
- **Application Layer**: 100% - Testes do LeadService com mocks
- **Infrastructure Layer**: 100% - Testes do DummyJSONClient
- **Presentation Layer**: Testes de integração dos endpoints

## Testando Manualmente

### Usando curl

**Criar lead:**
```bash
curl -X POST http://localhost:8000/leads \
  -H "Content-Type: application/json" \
  -d '{"name":"João Silva","email":"joao@example.com","phone":"+5511999999999"}'
```

**Listar leads:**
```bash
curl http://localhost:8000/leads
```

**Buscar lead por ID:**
```bash
curl http://localhost:8000/leads/{id}
```

### Usando Swagger UI

Acesse `http://localhost:8000/docs` para interface interativa de testes.

## Tecnologias

- **FastAPI**: Framework web moderno e de alta performance
- **Motor**: Driver assíncrono para MongoDB
- **Pydantic**: Validação de dados e serialização
- **httpx**: Cliente HTTP assíncrono para integração externa
- **MongoDB**: Banco de dados NoSQL para persistência
- **pytest**: Framework de testes com suporte assíncrono
- **pytest-cov**: Relatórios de cobertura de código

## Estrutura do Projeto

```
.
├── app/                          # Código fonte da aplicação
│   ├── domain/                   # Camada de domínio
│   ├── application/              # Camada de aplicação
│   ├── infrastructure/           # Camada de infraestrutura
│   ├── presentation/             # Camada de apresentação
│   ├── core/                     # Configurações e exceções
│   └── main.py                   # Ponto de entrada da aplicação
├── tests/                        # Testes automatizados
│   ├── unit/                     # Testes unitários
│   └── integration/              # Testes de integração
├── docker-compose.yml            # Configuração Docker Compose
├── Dockerfile                    # Imagem Docker da aplicação
├── requirements.txt              # Dependências de produção
├── requirements-dev.txt          # Dependências de desenvolvimento
├── pytest.ini                    # Configuração do pytest
├── .env.example                  # Exemplo de variáveis de ambiente
├── .gitignore                    # Arquivos ignorados pelo Git
└── README.md                     # Este arquivo
```

## Segurança

- O arquivo `.env` contém informações sensíveis e **NÃO** deve ser commitado
- Use `.env.example` como template para criar seu `.env` local
- Todas as variáveis de ambiente estão documentadas no `.env.example`
