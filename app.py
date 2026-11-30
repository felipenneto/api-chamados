from threading import Lock

from flask import Flask, jsonify, request

app = Flask(__name__)
chamados = {}
chamados_lock = Lock()


@app.get("/")
def inicio():
    return jsonify(mensagem="API de chamados em funcionamento")


@app.post("/chamados")
def cadastrar_chamado():
    dados = request.get_json()
    chamado = {
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }
    with chamados_lock:
        chamado_id = len(chamados) + 1
        chamado["id"] = chamado_id
        chamados[chamado_id] = chamado

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    with chamados_lock:
        lista = list(chamados.values())
    return jsonify(lista)


@app.get("/chamados/<int(signed=True):chamado_id>")
def consultar_chamado(chamado_id):
    chamado = chamados.get(chamado_id)
    if chamado is None:
        return jsonify(mensagem="Chamado não encontrado"), 404
    return jsonify(chamado)
