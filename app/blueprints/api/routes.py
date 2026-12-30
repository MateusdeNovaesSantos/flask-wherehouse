from flask import Blueprint, request, jsonify

api_bp = Blueprint("api_bp", __name__, url_prefix="/api")

@api_bp.route("/products", methods=["POST"])
def products():
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Nenhum JSON enviado"}), 400

    name = data.get("name")
    price = data.get("price")
    return jsonify({
        "mensagem": "Produto recebido com sucesso!",
        "produto": name,
        "price": price
    }), 201