# Estratégia de Rollback

## 1. Objetivo

Definir um procedimento para restaurar uma versão estável da aplicação em caso de falhas após alterações no código ou implantação de uma nova versão.

O rollback permite recuperar a estabilidade do sistema sem apagar o histórico de alterações do repositório.

## 2. Fluxo de CI/CD

O processo de entrega da aplicação segue as seguintes etapas:

1. O desenvolvedor envia alterações para a branch `main`.
2. O GitHub Actions executa o pipeline de CI.
3. O pipeline valida o código com Ruff, executa os testes automatizados e realiza o build da imagem Docker.
4. Após a validação, a aplicação pode ser implantada no Render.
5. A versão implantada é monitorada para identificar possíveis falhas.

## 3. Quando realizar rollback

O rollback pode ser necessário quando uma nova versão apresenta problemas como:

- Falhas na inicialização da aplicação.
- Erros inesperados nas requisições da API.
- Comportamentos incompatíveis com os requisitos.
- Problemas que comprometam a estabilidade ou o funcionamento dos endpoints.

## 4. Procedimento de rollback

Caso seja identificada uma falha relacionada a uma alteração recente:

1. Identificar o commit responsável pela alteração problemática.
2. Utilizar o comando `git revert` para criar um novo commit que reverta as modificações.
3. Executar os testes localmente, quando aplicável.
4. Enviar o commit de reversão para a branch `main`.
5. Aguardar a execução do pipeline de CI.
6. Após a validação, realizar o redeploy da versão corrigida no Render.
7. Verificar se os endpoints e funcionalidades principais voltaram a operar corretamente.

Exemplo:

```bash
git revert HASH_DO_COMMIT
git push origin main
```

O comando `git revert` preserva o histórico do Git, criando um novo commit que desfaz as alterações de outro commit.

## 5. Cuidados com o banco de dados

A reversão do código não garante a reversão das alterações realizadas no banco de dados.

Em alterações que envolvam migrations ou estrutura de tabelas, é necessário avaliar a compatibilidade entre a versão anterior da aplicação e o estado atual do banco.

Recomenda-se:

- Avaliar os impactos das migrations antes da implantação.
- Evitar alterações destrutivas sem planejamento.
- Realizar backups antes de mudanças críticas.
- Planejar estratégias específicas para recuperação de dados, quando necessário.

## 6. Considerações

A estratégia de rollback proposta utiliza o controle de versão do Git, a validação automatizada do GitHub Actions e o redeploy da aplicação hospedada no Render.

O procedimento busca reduzir o impacto de falhas e permitir a recuperação de uma versão estável, mantendo o histórico de alterações e favorecendo a rastreabilidade do processo.
