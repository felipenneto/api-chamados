# API de chamados de suporte

**Nome:** Felipe Alves Bezerra Neto

**Matrícula:** 2025017048

API Flask para cadastrar, listar e consultar chamados de suporte. Os chamados ficam em memória e a lista começa vazia sempre que o servidor é iniciado.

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
| `GET /` | `200 OK` com a mensagem “API de chamados em funcionamento”. |
| `POST /chamados` | `201 Created` com o chamado, um ID inteiro e o status inicial `aberto`. |
| `GET /chamados` | `200 OK` com todos os chamados. A resposta inicial é `[]`. |
| `GET /chamados/{id}` | `200 OK` com o chamado ou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`. |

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

Resposta JSON do primeiro cadastro:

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

```bash
curl -i http://localhost:5000/chamados
curl -i http://localhost:5000/chamados/1
```
