
# Testes Manuais da API de Chamados

## Ambiente de testes

- Data: 05/12/2026
- Ambiente: GitHub Codespaces
- Ferramenta: Swagger UI (Flasgger)
- Armazenamento: Em memória
- Atividade: Semana 03

## Resultados

| Teste | Operação | Resultado esperado | Resultado observado | Situação |
|---|---|---|---|---|
| 1 | GET /chamados | 200 e array vazio | 200 e [] | Sucesso |
| 2 | POST /chamados (dois cadastros) | 201, IDs distintos e status aberto | 201 em ambos, IDs 1 e 2 e status aberto | Sucesso |
| 3 | GET /chamados | 200 e dois registros | 200 com os dois chamados cadastrados | Sucesso |
| 4 | GET /chamados/1 e GET /chamados/2 | 200 e dados correspondentes | 200 em ambas as consultas | Sucesso |
| 5 | PUT /chamados/1 | 200, campos atualizados e ID preservado | 200, dados atualizados e ID 1 mantido | Sucesso |
| 6 | GET /chamados/1 e GET /chamados/2 | Primeiro atualizado e segundo preservado | 200 em ambas, com os dados esperados | Sucesso |
| 7 | DELETE /chamados/1 | 204 sem corpo | 204 sem corpo | Sucesso |
| 8 | GET /chamados/1 | 404 e mensagem JSON | 404 com mensagem "Chamado não encontrado" | Sucesso |
| 9 | GET /chamados | 200, apenas o segundo chamado | 200 com apenas o chamado de ID 2 | Sucesso |
| 10 | PUT /chamados/999 e DELETE /chamados/999 | 404 em ambas, sem alterar os registros | 404 em ambas e segundo chamado preservado | Sucesso |

## JSON utilizados nos testes

### Cadastro do primeiro chamado

POST /chamados

```json
{
  "titulo": "Computador não liga",
  "descricao": "Computador do setor administrativo não liga",
  "solicitante": "Felipe",
  "prioridade": "alta"
}
```

Resultado: HTTP 201, ID 1 e status aberto.

### Cadastro do segundo chamado

POST /chamados

```json
{
  "titulo": "Impressora offline",
  "descricao": "Impressora não está conectada à rede",
  "solicitante": "Maria",
  "prioridade": "media"
}
```

Resultado: HTTP 201, ID 2 e status aberto.

### Atualização do primeiro chamado

PUT /chamados/1

```json
{
  "titulo": "Computador reparado",
  "descricao": "Fonte de alimentação substituída",
  "solicitante": "Felipe",
  "status": "resolvido",
  "prioridade": "baixa"
}
```

Resultado: HTTP 200, campos atualizados e ID original preservado.

### Atualização de chamado inexistente

PUT /chamados/999

```json
{
  "titulo": "Computador reparado",
  "descricao": "Fonte de alimentação substituída",
  "solicitante": "Felipe",
  "status": "resolvido",
  "prioridade": "baixa"
}
```

Resultado: HTTP 404.

### Resposta para chamado inexistente

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Conclusão

Todos os dez cenários foram executados com sucesso pela
Swagger UI. A API apresentou o comportamento esperado nas
operações de cadastro, listagem, consulta, atualização e
exclusão, preservando a integridade dos registros em memória.

Não foram identificadas falhas durante a execução dos testes.
