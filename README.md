# Agenda Coletiva

Aplicação de agenda colaborativa desenvolvida em Django com sincronização em tempo real via WebSocket.

## Características

- ✅ Autenticação segura com JWT
- ✅ Agenda pessoal e coletiva (grupos/equipes)
- ✅ Sincronização em tempo real via WebSocket
- ✅ Cálculo de disponibilidade para encontrar horários livres
- ✅ Suporte a feriados
- ✅ Interface REST API completa

## Tecnologias

- **Backend**: Django 5.0 + Django REST Framework
- **WebSocket**: Django Channels
- **Banco de Dados**: PostgreSQL (produção) / SQLite (desenvolvimento)
- **Cache/WebSocket**: Redis
- **Autenticação**: JWT (Simple JWT)

## Estrutura do Projeto

```
agenda_coletiva/
├── backend/                    # Backend Django
│   ├── manage.py
│   ├── agenda_coletiva/        # Configurações do projeto
│   ├── apps/                   # Apps Django
│   │   ├── accounts/           # Autenticação e usuários
│   │   ├── groups/             # Grupos/equipes
│   │   ├── events/             # Eventos/compromissos
│   │   ├── availability/       # Cálculo de disponibilidade
│   │   └── holidays/            # Feriados
│   └── core/                   # Utilitários compartilhados
├── requirements.txt
├── docker-compose.yml
└── README.md
```

## Instalação

### Pré-requisitos

- Python 3.10+
- PostgreSQL (opcional para desenvolvimento)
- Redis (opcional para desenvolvimento)

### Desenvolvimento Local

1. Clone o repositório:
```bash
git clone <repository-url>
cd agendaColetiva
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite .env com suas configurações
```

5. (Opcional) Inicie PostgreSQL e Redis com Docker:
```bash
docker-compose up -d
```

6. Execute as migrações:
```bash
cd backend
python manage.py migrate
```

7. Crie um superusuário:
```bash
python manage.py createsuperuser
```

8. Inicie o servidor:
```bash
python manage.py runserver
```

O servidor estará disponível em `http://localhost:8000`

## Configuração

### Variáveis de Ambiente

Copie `.env.example` para `.env` e configure:

- `SECRET_KEY`: Chave secreta do Django
- `DEBUG`: True para desenvolvimento, False para produção
- `DATABASE_URL`: URL de conexão do PostgreSQL (opcional em dev)
- `REDIS_URL`: URL de conexão do Redis
- `ALLOWED_HOSTS`: Hosts permitidos
- `CORS_ALLOWED_ORIGINS`: Origens permitidas para CORS

### Desenvolvimento

Por padrão, o projeto usa SQLite em desenvolvimento (sem necessidade de PostgreSQL). Para usar PostgreSQL localmente, configure `DATABASE_URL` no `.env` ou use Docker Compose.

## API Endpoints

### Autenticação
- `POST /api/auth/register/` - Registrar novo usuário
- `POST /api/auth/login/` - Login
- `POST /api/auth/token/refresh/` - Atualizar token
- `GET /api/auth/profile/` - Perfil do usuário

### Grupos
- `GET /api/groups/` - Listar grupos
- `POST /api/groups/` - Criar grupo
- `GET /api/groups/{id}/` - Detalhes do grupo
- `POST /api/groups/{id}/add_member/` - Adicionar membro
- `DELETE /api/groups/{id}/remove_member/` - Remover membro

### Eventos
- `GET /api/events/` - Listar eventos
- `POST /api/events/` - Criar evento
- `GET /api/events/personal/` - Eventos pessoais
- `GET /api/events/group/?group_id={id}` - Eventos do grupo

### Disponibilidade
- `POST /api/availability/slots/` - Encontrar horários livres

### Feriados
- `GET /api/holidays/?year=2024&country=BR` - Listar feriados

## WebSocket

Conecte-se ao WebSocket para receber atualizações em tempo real:

```
ws://localhost:8000/ws/events/group/{group_id}/
```

## Deploy

### Railway / Render / Fly.io

1. Configure as variáveis de ambiente no painel do serviço
2. Configure `DATABASE_URL` (Neon PostgreSQL recomendado)
3. Configure `REDIS_URL` (Upstash Redis recomendado)
4. O `Procfile` já está configurado para usar Daphne

### Docker

```bash
docker build -t agenda-coletiva .
docker run -p 8000:8000 --env-file .env agenda-coletiva
```

## Licença

MIT
