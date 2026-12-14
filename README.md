# API de chamados de suporte

**Nome:** Felipe Alves Bezerra Neto

**Matrícula:** 2025017048

API Flask para cadastrar, listar, consultar, atualizar e excluir chamados de suporte. Os dados são armazenados em SQLite e permanecem disponíveis entre reinícios da API.

## Instalação e execução

Requisitos: Python 3.12 ou superior e uv.

Na pasta do repositório clonado, execute:

```bash
uv sync --locked
uv run flask --app app init-db
uv run flask --app app run --host=0.0.0.0 --port=5000
```

O comando `init-db` cria `instance/chamados.sqlite` e aplica o `schema.sql`. Você pode executá-lo novamente sem apagar os registros existentes.

A API fica disponível em [http://localhost:5000](http://localhost:5000). No GitHub Codespaces, abra o endereço encaminhado para a porta 5000 na aba **Portas** e acrescente `/apidocs/` para acessar a documentação.

## Documentação interativa

- [Swagger UI](http://localhost:5000/apidocs/)
- [Especificação Swagger em JSON](http://localhost:5000/apispec_1.json)

## Endpoints

| Método e rota | Resposta |
| --- | --- |
| `GET /` | `200 OK` com uma mensagem sobre o funcionamento da API. |
| `POST /chamados` | `201 Created` com o chamado, o ID gerado e o status inicial `aberto`. |
| `GET /chamados` | `200 OK` com um array de chamados ordenados por ID, ou `[]` se a tabela estiver vazia. |
| `GET /chamados/{id}` | `200 OK` com o chamado ou `404 Not Found`. |
| `PUT /chamados/{id}` | `200 OK` com o chamado atualizado e o ID original, ou `404 Not Found`. |
| `DELETE /chamados/{id}` | `204 No Content` com corpo vazio, ou `404 Not Found`. |

Quando o ID não existe, a API responde com `{"mensagem": "Chamado não encontrado"}`. Envie os corpos de cadastro e atualização com `Content-Type: application/json`. Os campos dos exemplos são obrigatórios e devem ser textos preenchidos. JSON inválido e campos ausentes ou inválidos retornam `400`. Requisições com outro tipo de conteúdo retornam `415`.

## Exemplo de cadastro

Envie o JSON abaixo em `POST /chamados`.

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Use o `id` retornado no cadastro para consultar, atualizar ou excluir esse chamado.

## Exemplo de atualização

Envie o JSON abaixo em `PUT /chamados/{id}`, substituindo `{id}` pelo identificador retornado no cadastro.

```json
{
  "titulo": "Impressora conectada",
  "descricao": "A conexão com a rede foi restabelecida.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "resolvido"
}
```

## Testes

O arquivo [TESTES.md](TESTES.md) descreve as requisições executadas e os resultados das verificações de persistência.
