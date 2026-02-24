from flask import Flask, request, jsonify
from models.item import Item

app = Flask(__name__)

# lista dos itens (dicionário com id como chave)
wishlist = {}
# id autoincrementador
item_id = 1

# rota que vai adicionar os itens
@app.route("/wishlist", methods=["POST"])
# compatibilidade com a rota antiga escrita com typo
@app.route("/whishlist", methods=["POST"])
def post_item():
    global item_id
    global wishlist

    data = request.get_json(silent=True) or {}
    if not data.get("name"):
        return jsonify({"message": "Campo 'name' é obrigatório"}), 400

    new_item = Item(id=item_id, name=data.get('name'), price=data.get('price'), qtd=data.get('qtd'), description=data.get('description'))

    wishlist[item_id] = new_item
    item_id += 1

    return jsonify({
        "message": "Novo item adicionado com sucesso",
        "item": new_item.to_dict()
    }), 201


@app.route("/wishlist", methods=["GET"])
def list_items():
    items = [item.to_dict() for item in wishlist.values()]
    return jsonify(items), 200

@app.route("/wishlist/<int:id>", methods=['GET'])
def list_item(id):
    for i in wishlist:
        if i.id == id:
            return jsonify(i.to_dict())
        
    return jsonify({'message': "Não foi possivel encontrar o item"}), 404

@app.route("/wishlist/<int:id>", methods=["PUT"])
def update