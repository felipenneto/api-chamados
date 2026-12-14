# Testes da semana 04

Execução em 14/12/2026 no GitHub Codespaces, com Python 3.14.2. As dependências foram instaladas com `uv sync --locked`, e o banco foi criado com `uv run flask --app app init-db` em uma cópia temporária do projeto.

Usei `urllib.request` como cliente HTTP para testar a API Flask em execução. Nos reinícios, encerrei o processo do Flask e iniciei outro no mesmo diretório para reutilizar o arquivo SQLite.

## Dados usados

- Chamado A. Título `Impressora sem conexao`, descrição `A impressora do laboratorio nao aparece na rede.`, solicitante `Ana` e prioridade `media`.
- Chamado B. Título `Rede lenta`, descrição `Acesso instavel`, solicitante `Bruno` e prioridade `alta`.
- Atualização do chamado A. Título `Impressora conectada`, descrição `Conexao restabelecida`, solicitante `Carla`, prioridade `baixa` e status `resolvido`.

As rotas com identificador usaram os IDs retornados pelos cadastros. Nesta execução, o SQLite retornou `1` para A e `2` para B.

## Resultados observados

| Etapa | Requisição ou ação | Resultado |
| --- | --- | --- |
| Banco recém-criado | `GET /chamados` | **200** com `[]`. |
| Documentação | `GET /apidocs/` e `GET /apispec_1.json` | **200** nos dois endereços. O HTML continha a interface Swagger, e a especificação listou os cinco métodos do CRUD. A resposta 204 da exclusão estava documentada sem esquema de corpo. |
| Cadastro e listagem | `POST /chamados` para A e B, depois `GET /chamados` | **201** em cada cadastro, com IDs distintos e status `aberto`, inclusive quando o corpo do cadastro de A enviou `resolvido`. A listagem retornou **200** com A e B. |
| Primeiro reinício | `GET /chamados/{id}` para A e B | **200** para ambos, com os dados originais. |
| Validação | Cadastro com campos inválidos, cadastro com JSON malformado, cadastro com texto simples e atualização de A sem status | **400**, **400**, **415** e **400**, respectivamente. A consulta seguinte confirmou que A manteve os dados originais. |
| Atualização | `PUT /chamados/{id}` para A, incluindo no corpo o ID de B, depois consulta de B | **200** com os cinco campos atualizados e o ID original de A. B manteve seus dados. |
| Segundo reinício | Consultas de A e B | **200** com os novos dados de A e os dados originais de B. |
| Exclusão | `DELETE /chamados/{id}` para A, depois consulta de B | **204** com corpo vazio. B continuou acessível com **200** e preservou os dados. |
| Terceiro reinício | `GET`, `PUT` e `DELETE` para o ID excluído, depois `GET /chamados` | As três operações retornaram **404** com `{"mensagem": "Chamado não encontrado"}`. A listagem retornou **200** com apenas B. |
| Nova inicialização | Executar `init-db` novamente, iniciar a API e listar | O comando foi concluído com sucesso e `GET /chamados` retornou **200** com B intacto. |
