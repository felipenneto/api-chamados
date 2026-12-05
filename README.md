
# API de chamados de suporte

**Nome:** Felipe Alves Bezerra Neto

**Matrícula:** 2025017048

API Flask para cadastrar, listar, consultar, atualizar e excluir chamados de suporte. Os chamados ficam em memória e a lista começa vazia sempre que o servidor é iniciado.

A API possui documentação interativa utilizando Flasgger com Swagger 2.0.

## Instalação e execução

Na pasta do projeto, com Python 3.12 ou superior e uv instalados, execute:

```bash
uv sync --locked
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A API fica disponível em [http://localhost:5000](http://localhost:5000). No GitHub Codespaces, use a URL encaminhada na aba **Portas** para a porta 5000.

## Endpoints

| Método e rota | Resposta |
| --- | --- |
| `GET /` | `200 OK` com a mensagem "API de chamados em funcionamento". |
| `POST /chamados` | `201 Created` com o chamado, um ID inteiro e o status inicial `aberto`. |
| `GET /chamados` | `200 OK` com todos os chamados. A resposta inicial é `[]`. |
| `GET /chamados/{chamado_id}` | `200 OK` com o chamado ou `404 Not Found` quando não encontrado. |
| `PUT /chamados/{chamado_id}` | `200 OK` com o chamado atualizado, preservando o ID, ou `404 Not Found` quando não encontrado. |
| `DELETE /chamados/{chamado_id}` | `204 No Content` sem corpo na resposta ou `404 Not Found` quando não encontrado. |

Para chamados inexistentes, a API retorna:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Documentação

A documentação foi desenvolvida utilizando Flasgger com Swagger 2.0 e contempla todas as operações da API.

- Swagger UI: [http://localhost:5000/apidocs/](http://localhost:5000/apidocs/)
- Especificação JSON: [http://localhost:5000/apispec_1.json](http://localhost:5000/apispec_1.json)

A Swagger UI permite consultar a documentação e executar requisições diretamente pelo navegador.

## Exemplo de cadastro

Com o servidor ligado, abra outro terminal Bash e execute:

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H 'Content-Type: application/json' \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

Resposta JSON do primeiro cadastro, com o servidor recém-iniciado:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

## Exemplo de listagem e consulta

```bash
curl -i http://localhost:5000/chamados
curl -i http://localhost:5000/chamados/1
```

## Exemplo de atualização

```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H 'Content-Type: application/json' \
  -d '{
    "titulo": "Impressora conectada",
    "descricao": "A conexão com a rede foi restabelecida.",
    "solicitante": "Ana",
    "status": "resolvido",
    "prioridade": "baixa"
  }'
```

A atualização retorna HTTP 200 com os campos atualizados e preserva o ID original do chamado.

## Exemplo de exclusão

```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

A exclusão retorna HTTP 204, sem corpo na resposta.

Nos exemplos de consulta, atualização e exclusão, utilize o ID retornado no cadastro do chamado.

## Testes manuais

Foram realizados dez cenários de testes pela Swagger UI, contemplando todas as operações do CRUD, incluindo consultas, atualizações e exclusões de chamados inexistentes.

Todos os cenários apresentaram os resultados esperados.

Os resultados detalhados e os dados utilizados nas requisições estão disponíveis no arquivo [TESTES.md](TESTES.md).
