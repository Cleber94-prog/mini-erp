from flask import Flask, jsonify
from services.estoque_service import listar_produtos

app = Flask(__name__)

@app.route("/produtos")
def produtos():
    dados = listar_produtos()
    return jsonify(dados)

if __name__ == "__main__":
    app.run(debug=True)