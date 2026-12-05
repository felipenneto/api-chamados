
from threading import Lock

from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API para gerenciamento de chamados em memória.",
        "version": "1.0.0"
    }
})

chamados = {}
chamados_lock = Lock()
proximo_id = 1


@app.get("/")
def inicio():
    """
    Verifica o funcionamento da API.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento.
    """
    return jsonify(mensagem="API de chamados em funcionamento")


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastra um novo chamado com status aberto.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: chamado
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Problema no computador
            descricao:
              type: string
              example: Computador não liga
            solicitante:
              type: string
              example: João
            prioridade:
              type: string
              example: alta
    responses:
      201:
        description: Chamado cadastrado com sucesso.
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    with chamados_lock:
        chamado_id = proximo_id
        proximo_id += 1
        chamado["id"] = chamado_id
        chamados[chamado_id] = chamado

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados ou array vazio.
        schema:
          type: array
          items:
            type: object
    """
    with chamados_lock:
        lista = list(chamados.values())

    return jsonify(lista), 200


@app.get("/chamados/<int(signed=True):chamado_id>")
def consultar_chamado(chamado_id):
    """
    Consulta um chamado pelo seu identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      200:
        description: Chamado encontrado.
      404:
        description: Chamado não encontrado.
    """
    with chamados_lock:
        chamado = chamados.get(chamado_id)

        if chamado is None:
            return jsonify(mensagem="Chamado não encontrado"), 404

        return jsonify(chamado), 200


@app.put("/chamados/<int(signed=True):chamado_id>")
def atualizar_chamado(chamado_id):
    """
    Atualiza os campos editáveis de um chamado existente.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
      - name: chamado
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Computador reparado
            descricao:
              type: string
              example: Fonte de alimentação substituída
            solicitante:
              type: string
              example: João
            status:
              type: string
              example: resolvido
            prioridade:
              type: string
              example: baixa
    responses:
      200:
        description: Chamado atualizado com sucesso.
      404:
        description: Chamado não encontrado.
    """
    with chamados_lock:
        if chamado_id not in chamados:
            return jsonify(mensagem="Chamado não encontrado"), 404

        dados = request.get_json()

        chamado = {
            "id": chamado_id,
            "titulo": dados["titulo"],
            "descricao": dados["descricao"],
            "solicitante": dados["solicitante"],
            "status": dados["status"],
            "prioridade": dados["prioridade"],
        }

        chamados[chamado_id] = chamado

        return jsonify(chamado), 200


@app.delete("/chamados/<int(signed=True):chamado_id>")
def excluir_chamado(chamado_id):
    """
    Exclui um chamado existente pelo identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      204:
        description: Chamado excluído com sucesso, sem corpo.
      404:
        description: Chamado não encontrado.
    """
    with chamados_lock:
        if chamado_id not in chamados:
            return jsonify(mensagem="Chamado não encontrado"), 404

        del chamados[chamado_id]

    return "", 204
