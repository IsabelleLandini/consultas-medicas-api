# Consultas Médicas API

API REST para gerenciamento de profissionais da área médica e agendamentos de consultas, desenvolvida com Python, Django e Django REST Framework.

Projeto desenvolvido como desafio técnico, com foco em arquitetura backend, persistência de dados, autenticação, testes automatizados, containerização e integração contínua.

## Acesso à aplicação

- **API em produção (Swagger):** https://consultas-medicas-api.onrender.com/api/docs/
- **Redoc:** https://consultas-medicas-api.onrender.com/api/redoc/
- **Schema OpenAPI:** https://consultas-medicas-api.onrender.com/api/schema/

A documentação interativa está disponível pelo Swagger e pelo Redoc. O Schema OpenAPI disponibiliza o documento que descreve os endpoints, parâmetros e estruturas de dados da API.

## Funcionalidades

### Profissionais

- Cadastro, listagem, consulta, atualização e exclusão.
- Validação de campos obrigatórios e dados textuais.

### Agendamentos

- Cadastro, listagem, consulta, atualização e exclusão.
- Associação a profissionais por chave estrangeira.
- Filtro por profissional.

### Segurança e documentação

- Autenticação por token.
- Proteção dos endpoints por autenticação.
- Logging de requisições por middleware.
- Documentação OpenAPI com Swagger e Redoc.

### Pagamentos (Mock)

- Criação de pagamentos associados a agendamentos.
- Simulação de taxa de gateway e divisão de valores entre profissional e plataforma.
- Persistência dos valores e status do pagamento.
- Endpoint autenticado para criação de pagamentos.

A integração utiliza um gateway simulado inspirado no fluxo do Asaas, sem comunicação com a API externa ou cobranças reais. A divisão ilustrativa é de 80% para o profissional e 20% para a plataforma, sobre o valor líquido após uma taxa fictícia de 2,99%.

Esses valores são exclusivamente demonstrativos e não representam tarifas ou condições comerciais reais do Asaas.

## Tecnologias

- Python 3.13
- Django 5.2
- Django REST Framework
- PostgreSQL 17
- Django ORM
- Poetry
- Docker e Docker Compose
- Token Authentication
- drf-spectacular / OpenAPI
- Ruff
- Coverage.py
- GitHub Actions

## Requisitos

- Python 3.13
- Poetry 2.2.1
- Docker Desktop com Docker Compose ou PostgreSQL 17
- Git

## Executar localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/IsabelleLandini/consultas-medicas-api.git
cd consultas-medicas-api
```

### 2. Instalar dependências

```bash
poetry install
```

### 3. Configurar ambiente

```powershell
Copy-Item .env.example .env
```

Configure as variáveis de ambiente no arquivo `.env`, incluindo as credenciais do banco de dados e a chave secreta do Django.

O arquivo `.env` não deve ser versionado.

### 4. Iniciar o banco com Docker

```bash
docker compose up -d db
```

### 5. Executar migrações

```bash
poetry run python manage.py migrate
```

### 6. Criar usuário administrativo

```bash
poetry run python manage.py createsuperuser
```

### 7. Iniciar a API

```bash
poetry run python manage.py runserver
```

A API estará disponível em:

http://127.0.0.1:8000/

## Endpoints

Todos os endpoints funcionais da API, exceto o de obtenção do token (`/api/token/`), exigem autenticação.

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/api/token/` | Obter token |
| GET | `/api/professionals/` | Listar profissionais |
| POST | `/api/professionals/` | Cadastrar profissional |
| GET | `/api/professionals/{id}/` | Consultar profissional |
| PUT / PATCH | `/api/professionals/{id}/` | Atualizar profissional |
| DELETE | `/api/professionals/{id}/` | Excluir profissional |
| GET | `/api/appointments/` | Listar agendamentos |
| POST | `/api/appointments/` | Cadastrar agendamento |
| GET | `/api/appointments/{id}/` | Consultar agendamento |
| PUT / PATCH | `/api/appointments/{id}/` | Atualizar agendamento |
| DELETE | `/api/appointments/{id}/` | Excluir agendamento |
| POST | `/api/payments/` | Criar pagamento simulado |

### Filtro de agendamentos

```http
GET /api/appointments/?professional_id=1
```

### Autenticação

Obtenha um token enviando as credenciais:

```http
POST /api/token/
Content-Type: application/json
```

```json
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

Utilize o token nas requisições protegidas:

```http
Authorization: Token seu_token
```

## Documentação da API

Com a aplicação em execução:

- **Swagger:** http://127.0.0.1:8000/api/docs/
- **Redoc:** http://127.0.0.1:8000/api/redoc/
- **Schema OpenAPI:** http://127.0.0.1:8000/api/schema/

O Redoc utiliza a versão 2.5.4, fixada na configuração do drf-spectacular para garantir compatibilidade com a integração da documentação.

## Testes e qualidade

A aplicação possui 36 testes automatizados, cobrindo endpoints, autenticação, validações, relacionamentos entre modelos, regras de negócio e cálculos do pagamento simulado.

A suíte apresenta 97% de cobertura de instruções, verificada com Coverage.py, superando o mínimo de 70% estabelecido pelo desafio técnico.

### Executar os testes

```bash
poetry run python manage.py test
```

### Executar análise estática com Ruff

```bash
poetry run ruff check .
```

### Verificar cobertura de testes

```bash
poetry run coverage run --source=professionals,appointments,payments,config manage.py test
poetry run coverage report
```

## Docker

O projeto utiliza Docker Compose para inicialização do PostgreSQL e possui um Dockerfile para construção da imagem da aplicação.

```bash
docker compose up -d db
docker build -t consultas-medicas-api .
```

O Docker Compose atual inicializa o banco de dados. A API pode ser executada separadamente no ambiente local por meio do Django.

O Dockerfile utiliza Gunicorn como servidor WSGI para iniciar a aplicação Django no container, com configuração voltada à execução em produção.

## CI/CD

O projeto utiliza GitHub Actions para Integração Contínua (CI) e Render para Entrega Contínua (CD).

- **CI:** executa automaticamente a análise estática com Ruff, os testes automatizados, a construção da imagem Docker e a verificação de configuração do Django a cada push ou pull request para a branch `main`.
- **CD:** o Render está configurado com Auto-Deploy (`On Commit`) na branch `main`, realizando automaticamente o build e a publicação da aplicação sempre que um novo commit é enviado para essa branch.

O deploy é acompanhado pelo painel do Render, onde é possível verificar o status da publicação.

## Rollback

A estratégia de rollback está documentada em [`docs/rollback.md`](docs/rollback.md).

A proposta consiste em reverter a versão problemática pelo Git, executar novamente as validações e realizar o redeploy da versão estável. Alterações de banco de dados exigem atenção adicional para evitar perda ou incompatibilidade de dados.

## Uso de IA como Ferramenta de Apoio

O ChatGPT foi utilizado como ferramenta de apoio em diferentes etapas do desenvolvimento, incluindo:

- **Planejamento:** apoio na definição da arquitetura, organização dos aplicativos e estruturação das funcionalidades.
- **Aprendizado técnico:** esclarecimento de conceitos relacionados ao Django, Django REST Framework, ORM, autenticação, relacionamentos entre modelos e integração de pagamentos.
- **Resolução de problemas:** investigação de erros, análise de comportamentos inesperados e identificação de possíveis causas e soluções.
- **Revisão e refatoração:** análise de implementações, sugestões de melhorias na organização do código, revisão de docstrings e comentários.
- **Documentação e testes:** apoio na elaboração do README, documentação da API e análise dos resultados dos testes automatizados.

As sugestões foram analisadas criticamente e adaptadas aos requisitos do projeto. As implementações foram avaliadas por meio de testes automatizados, análise estática com Ruff e verificações manuais.

A IA foi utilizada como recurso de apoio ao aprendizado e à produtividade, mantendo a responsabilidade pelas decisões técnicas, implementação e validação das soluções.

Nenhuma credencial, senha ou informação sensível foi compartilhada durante as interações.

## 👩🏻‍💻 Autora

**Isabelle Landini**

- [GitHub](https://github.com/IsabelleLandini)
- [Portfólio](https://isabellelandini-portfolio.vercel.app)
