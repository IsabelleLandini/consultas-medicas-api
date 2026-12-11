# Consultas Médicas API

API REST para gerenciamento de profissionais da área médica e agendamentos de consultas, desenvolvida com Python, Django e Django REST Framework.

Projeto desenvolvido como desafio técnico, com foco em arquitetura backend, persistência de dados, autenticação, testes automatizados, containerização e integração contínua.

## Acesso à aplicação

- **API em produção (Swagger):** https://consultas-medicas-api.onrender.com/api/docs/
- **Redoc:** https://consultas-medicas-api.onrender.com/api/redoc/
- **Schema OpenAPI:** https://consultas-medicas-api.onrender.com/api/schema/

A documentação interativa está disponível pelo Swagger e pelo Redoc. O Schema OpenAPI descreve os endpoints, parâmetros e estruturas de dados da API.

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
- Render
- Postman

## Decisões técnicas e justificativas

O desenvolvimento deste projeto também representou meu primeiro contato com Django e Django REST Framework. O desafio proporcionou a oportunidade de aprender um novo framework e aplicar seus recursos na construção de uma API REST completa, desde a modelagem dos dados até autenticação, testes automatizados, containerização e deploy.

As escolhas tecnológicas foram orientadas pelos requisitos do desafio e pela busca de uma solução organizada, segura, testável e de fácil manutenção.

- **Django e Django REST Framework:** escolhidos para estruturar o backend e desenvolver os endpoints REST com recursos de validação, serialização e autenticação, favorecendo a organização e a manutenção da aplicação.
- **PostgreSQL:** escolhido para persistência dos dados e integridade dos relacionamentos entre profissionais, agendamentos e pagamentos.
- **Django ORM:** utilizado para interagir com o banco por meio dos modelos Python, reduzindo a necessidade de SQL manual e mantendo as consultas integradas à estrutura da aplicação.
- **Token Authentication:** implementada para restringir o acesso aos endpoints funcionais da API, mantendo a obtenção do token disponível para autenticação dos clientes.
- **Poetry:** utilizado para centralizar o gerenciamento das dependências e facilitar a reprodução do ambiente Python.
- **Docker e Docker Compose:** utilizados para padronizar a execução da API e do banco em containers separados, simplificando a inicialização e reduzindo diferenças entre ambientes.
- **GitHub Actions:** utilizado para automatizar verificações de qualidade, testes, análise de cobertura e validação da construção da imagem Docker.
- **Ruff e Coverage.py:** escolhidos para auxiliar na manutenção da qualidade do código e acompanhar a abrangência dos testes automatizados.
- **drf-spectacular:** adotado para gerar a documentação OpenAPI e disponibilizar Swagger e Redoc.
- **Gateway de pagamento simulado:** implementado para demonstrar o fluxo de processamento, cálculo e persistência de pagamentos sem depender de integração externa ou realizar cobranças reais.
- **Postman:** utilizado para realizar testes manuais dos endpoints durante o desenvolvimento, verificando respostas HTTP, autenticação, validações e comportamento das operações, complementando os testes automatizados.

## Requisitos

### Execução local
- Git
- Python 3.13
- Poetry 2.2.1
- Docker Desktop com Docker Compose, para executar o PostgreSQL

### Execução com Docker
- Git
- Docker Desktop com Docker Compose

O PostgreSQL 17 é disponibilizado pela imagem Docker, não sendo necessário instalá-lo diretamente na máquina.

## Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/IsabelleLandini/consultas-medicas-api.git
cd consultas-medicas-api
```

Copie o arquivo de exemplo para criar sua configuração local:

**PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Configure as variáveis necessárias no arquivo `.env`, incluindo as credenciais do banco de dados e a chave secreta do Django.

O arquivo `.env` não deve ser versionado.

## Executar localmente

Nesta modalidade o PostgreSQL é executado em container e a API é iniciada pelo ambiente Python gerenciado pelo Poetry.

### 1. Instalar dependências

```bash
poetry install
```

### 2. Iniciar o banco de dados

```bash
docker compose up -d db
```

### 3. Executar migrações

```bash
poetry run python manage.py migrate
```

### 4. Criar usuário administrativo

```bash
poetry run python manage.py createsuperuser
```

### 5. Iniciar a API

```bash
poetry run python manage.py runserver
```

A aplicação estará disponível em:

- **API:** http://127.0.0.1:8000/
- **Swagger:** http://127.0.0.1:8000/api/docs/
- **Redoc:** http://127.0.0.1:8000/api/redoc/
- **Schema OpenAPI:** http://127.0.0.1:8000/api/schema/

## Executar com Docker

Nesta modalidade, a API Django e o PostgreSQL são executados em containers separados, gerenciados pelo Docker Compose.

O Compose configura a comunicação entre os serviços, aguarda o banco estar saudável antes de iniciar a API e mantém os dados do PostgreSQL em um volume persistente.

### 1. Construir e iniciar os containers

```bash
docker compose up -d --build
```

O comando constrói a imagem da aplicação e inicia os serviços da API e do PostgreSQL em segundo plano.

### 2. Executar migrações

```bash
docker compose exec api python manage.py migrate
```

### 3. Criar usuário administrativo

```bash
docker compose exec api python manage.py createsuperuser
```

### 4. Acessar a aplicação

- **API:** http://localhost:8000/
- **Swagger:** http://localhost:8000/api/docs/
- **Redoc:** http://localhost:8000/api/redoc/
- **Schema OpenAPI:** http://localhost:8000/api/schema/

### Verificar os containers

```bash
docker compose ps
```

### Encerrar os serviços

```bash
docker compose down
```

Para encerrar os serviços e remover também o volume de dados do banco:

```bash
docker compose down -v
```

A opção `-v` remove os dados persistidos do PostgreSQL. Utilize-a com cuidado.

O Dockerfile utiliza Gunicorn como servidor WSGI para executar a aplicação Django no container.

## Endpoints e autenticação

A maioria dos endpoints funcionais da API exige autenticação por token. As exceções são a rota raiz (`/`), que disponibiliza informações básicas sobre a aplicação, e o endpoint de obtenção de token (`/api/token/`).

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

## CI/CD

O projeto utiliza GitHub Actions para Integração Contínua (CI) e Render para Entrega Contínua (CD).

### Integração Contínua (CI)

O GitHub Actions executa automaticamente:

- Análise estática com Ruff.
- Testes automatizados.
- Verificação de cobertura mínima de 70%.
- Construção da imagem Docker.
- Validação da configuração do Django.

O pipeline é acionado a cada push ou pull request para a branch `main`.

### Entrega Contínua (CD)

O Render está configurado com Auto-Deploy (`On Commit`) na branch `main`, realizando automaticamente o build e a publicação da aplicação sempre que um novo commit é enviado para essa branch.

O deploy é acompanhado pelo painel do Render, onde é possível verificar o status da publicação.

## Desafios encontrados e melhorias implementadas

Durante o desenvolvimento, alguns desafios exigiram investigação, ajustes de configuração e validação prática das soluções.

### Configuração e execução com Docker

Inicialmente, o ambiente Docker Compose estava configurado para executar apenas o banco de dados, enquanto a API era iniciada separadamente pelo Django.

A configuração foi evoluída para executar a API e o PostgreSQL em containers separados, com comunicação entre os serviços e verificação de disponibilidade do banco antes da inicialização da aplicação.

A solução foi validada por meio da inicialização dos containers, execução das migrações e acesso à documentação Swagger local.

### Variáveis de ambiente

Durante a validação do Docker Compose, foi identificado um conflito entre variáveis de ambiente previamente definidas no PowerShell e os valores configurados no arquivo `.env`.

A investigação permitiu identificar a origem da divergência e ajustar o ambiente de execução, garantindo a utilização das configurações esperadas pelos serviços.

### Disponibilização da rota raiz

Durante os testes locais, foi identificado que o acesso à raiz da aplicação retornava HTTP 404, pois não havia uma rota específica configurada para esse endereço.

Foi implementado um endpoint público na raiz da API, retornando informações básicas sobre a aplicação e um caminho para a documentação, mantendo os endpoints funcionais protegidos por autenticação.

### Controle de qualidade no pipeline

Durante a configuração da integração contínua, foi necessário estabelecer
critérios objetivos para validar a qualidade da aplicação.

O pipeline passou a executar os testes automatizados, verificar a cobertura
mínima de 70%, realizar análise estática com Ruff e validar a construção
da imagem Docker.

Essa configuração permite identificar problemas antes da publicação
e interromper o fluxo caso alguma verificação falhe.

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


## 👩🏻‍💻 Autora

**Isabelle Landini**

- [GitHub](https://github.com/IsabelleLandini)
- [Portfólio](https://isabellelandini-portfolio.vercel.app)
