import sqlite3
from pathlib import Path

import click
from flask import Flask, g, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
app.config["DATABASE"] = Path(app.instance_path) / "chamados.sqlite"

CAMPOS_CADASTRO = ("titulo", "descricao", "solicitante", "prioridade")
CAMPOS_ATUALIZACAO = (*CAMPOS_CADASTRO, "status")
PROPRIEDADES = {
    "titulo": {"type": "string", "example": "Impressora sem conexão"},
    "descricao": {"type": "string", "example": "A impressora não aparece na rede."},
    "solicitante": {"type": "string", "example": "Ana"},
    "prioridade": {"type": "string", "example": "media"},
    "status": {"type": "string", "example": "resolvido"},
}

swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API para gerenciamento de chamados persistidos em SQLite.",
        "version": "1.0.0",
    },
    "produces": ["application/json"],
    "definitions": {
        "CadastroChamado": {
            "type": "object",
            "required": list(CAMPOS_CADASTRO),
            "properties": {campo: PROPRIEDADES[campo] for campo in CAMPOS_CADASTRO},
        },
        "AtualizacaoChamado": {
            "type": "object",
            "required": list(CAMPOS_ATUALIZACAO),
            "properties": PROPRIEDADES,
        },
        "Chamado": {
            "type": "object",
            "required": ["id", *CAMPOS_ATUALIZACAO],
            "properties": {
                "id": {"type": "integer", "format": "int64"},
                **PROPRIEDADES,
                "status": {"type": "string", "example": "aberto"},
            },
        },
        "Mensagem": {
            "type": "object",
            "required": ["mensagem"],
            "properties": {"mensagem": {"type": "string"}},
        },
    },
})


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def fechar_db(_erro):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.cli.command("init-db")
def inicializar_banco():
    """Cria a tabela de chamados e preserva os registros existentes."""
    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    db = get_db()
    with app.open_resource("schema.sql") as schema:
        db.executescript(schema.read().decode("utf-8"))
    db.commit()
    click.echo("Banco de dados inicializado.")


def validar_chamado(campos):
    if not request.is_json:
        return None, (jsonify(mensagem="Envie os dados como JSON"), 415)

    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return None, (jsonify(mensagem="Envie um objeto JSON válido"), 400)

    for campo in campos:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return None, (jsonify(mensagem=f"Campo obrigatório ou inválido: {campo}"), 400)

    return tuple(dados[campo] for campo in campos), None


def buscar_chamado(db, chamado_id):
    return db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status "
        "FROM chamados WHERE id = ?",
        (str(chamado_id),),
    ).fetchone()


def chamado_nao_encontrado():
    return jsonify(mensagem="Chamado não encontrado"), 404


@app.get("/")
def inicio():
    """
    Verifica o funcionamento da API.
    ---
    tags: [Geral]
    responses:
      200:
        description: API em funcionamento.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    return jsonify(mensagem="API de chamados em funcionamento")


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastra um chamado com status inicial aberto e ID gerado pelo SQLite.
    ---
    tags: [Chamados]
    consumes: [application/json]
    parameters:
      - name: chamado
        in: body
        required: true
        schema:
          $ref: '#/definitions/CadastroChamado'
    responses:
      201:
        description: Chamado cadastrado.
        schema:
          $ref: '#/definitions/Chamado'
      400:
        description: JSON inválido ou campo obrigatório ausente ou inválido.
        schema:
          $ref: '#/definitions/Mensagem'
      415:
        description: Conteúdo enviado sem tipo JSON.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    valores, erro = validar_chamado(CAMPOS_CADASTRO)
    if erro is not None:
        return erro

    db = get_db()
    with db:
        resultado = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) "
            "VALUES (?, ?, ?, ?, ?)",
            (*valores, "aberto"),
        )
        chamado = buscar_chamado(db, resultado.lastrowid)

    return jsonify(dict(chamado)), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista os chamados em ordem de ID.
    ---
    tags: [Chamados]
    responses:
      200:
        description: Array de chamados, vazio quando não houver registros.
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    chamados = get_db().execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status "
        "FROM chamados ORDER BY id"
    ).fetchall()
    return jsonify([dict(chamado) for chamado in chamados]), 200


@app.get("/chamados/<int(signed=True):chamado_id>")
def consultar_chamado(chamado_id):
    """
    Consulta um chamado pelo ID.
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        format: int64
        required: true
    responses:
      200:
        description: Chamado encontrado.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_chamado(get_db(), chamado_id)
    if chamado is None:
        return chamado_nao_encontrado()
    return jsonify(dict(chamado)), 200


@app.put("/chamados/<int(signed=True):chamado_id>")
def atualizar_chamado(chamado_id):
    """
    Atualiza os cinco campos editáveis e preserva o ID do chamado.
    ---
    tags: [Chamados]
    consumes: [application/json]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        format: int64
        required: true
      - name: chamado
        in: body
        required: true
        schema:
          $ref: '#/definitions/AtualizacaoChamado'
    responses:
      200:
        description: Chamado atualizado.
        schema:
          $ref: '#/definitions/Chamado'
      400:
        description: JSON inválido ou campo obrigatório ausente ou inválido.
        schema:
          $ref: '#/definitions/Mensagem'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
      415:
        description: Conteúdo enviado sem tipo JSON.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    db = get_db()
    valores, erro = validar_chamado(CAMPOS_ATUALIZACAO)
    if erro is not None:
        if buscar_chamado(db, chamado_id) is None:
            return chamado_nao_encontrado()
        return erro

    with db:
        resultado = db.execute(
            "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, "
            "prioridade = ?, status = ? WHERE id = ?",
            (*valores, str(chamado_id)),
        )
        if resultado.rowcount == 0:
            return chamado_nao_encontrado()
        chamado = buscar_chamado(db, chamado_id)

    return jsonify(dict(chamado)), 200


@app.delete("/chamados/<int(signed=True):chamado_id>")
def excluir_chamado(chamado_id):
    """
    Exclui o chamado identificado pelo ID.
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        format: int64
        required: true
    responses:
      204:
        description: Chamado excluído. Resposta sem corpo.
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    db = get_db()
    with db:
        resultado = db.execute("DELETE FROM chamados WHERE id = ?", (str(chamado_id),))

    if resultado.rowcount == 0:
        return chamado_nao_encontrado()
    return "", 204
