from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from modelo import Cadastro, Filme
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

app = Flask(__name__)
CORS(app)

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)


@app.route("/")
def home():
    return render_template("entrar.html")


@app.route("/entrar")
def entrar():
    return render_template("entrar.html")


@app.route("/recuperar")
def recuperar():
    return render_template("recuperar.html")


@app.route("/streaming")
def streaming_page():
    return render_template("streaming.html")


# -------- CADASTRO --------
@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "GET":
        return render_template("cadastro.html")

    dados = request.get_json()
    gmail = dados.get("gmail")
    senha = dados.get("senha")
    nome = dados.get("nome")  # pode ser None, sem problema

    if not gmail or not senha:
        return jsonify({"erro": "Email e senha são obrigatórios"}), 400

    session = Session()
    novo = Cadastro(nome=nome, gmail=gmail, senha=senha)
    session.add(novo)
    session.commit()
    session.close()

    return jsonify({"mensagem": "Cadastro realizado com sucesso!"}), 201


# -------- LOGIN --------
@app.route("/login", methods=["POST"])
def login():
    dados = request.get_json()
    gmail = dados.get("gmail")
    senha = dados.get("senha")

    session = Session()
    usuario = session.query(Cadastro).filter_by(gmail=gmail, senha=senha).first()
    session.close()

    if usuario:
        return jsonify({"mensagem": "Login autorizado"}), 200
    return jsonify({"erro": "Email ou senha incorretos"}), 401


# -------- LISTAR CADASTROS --------
@app.route("/cadastros", methods=["GET"])
def listar_cadastros():
    session = Session()
    cadastros = session.query(Cadastro).all()
    resultado = [{"id": c.id, "gmail": c.gmail} for c in cadastros]
    session.close()
    return jsonify(resultado)


# -------- EXCLUIR --------
@app.route("/excluir/<int:id>", methods=["DELETE"])
def excluir_usuario(id):
    session = Session()
    usuario = session.query(Cadastro).filter_by(id=id).first()

    if not usuario:
        session.close()
        return jsonify({"erro": "Usuário não encontrado"}), 404

    session.delete(usuario)
    session.commit()
    session.close()
    return jsonify({"mensagem": "Usuário excluído com sucesso!"})


# -------- FILMES --------
@app.route("/filmes", methods=["GET"])
def listar_filmes():
    session = Session()
    filmes = session.query(Filme).all()
    resultado = [
        {
            "id": f.id,
            "titulo": f.titulo,
            "genero": f.genero,
            "data": f.data,
            "descricao": f.descricao,
            "link": f.link,
        }
        for f in filmes
    ]
    session.close()
    return jsonify(resultado)


@app.route("/filmes", methods=["POST"])
def adicionar_filme():
    dados = request.get_json()
    session = Session()
    novo = Filme(
        titulo=dados.get("titulo"),
        genero=dados.get("genero"),
        data=dados.get("data"),
        descricao=dados.get("descricao"),
        link=dados.get("link"),
    )
    session.add(novo)
    session.commit()
    session.close()
    return jsonify({"mensagem": "Filme inserido com sucesso!"}), 201


if __name__ == "__main__":
    app.run(debug=True)
