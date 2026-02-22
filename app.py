from flask import Flask, requests, jsonify
from models.itens import Item

app = Flask(__name__)

#lista dos itens
wishlist = {}
#id autoincrementador
item_id = 1

#rota que vai adicionar os itens 
@app.route("/whishlist", methods=["POST"])
def post_item():
    # pegando o 
    data = requests.to_json()
    new_item = Item(id=item_id, name=data.get('name'), price=data.get('price'), qtd=data.get('qtd'), description=data.get('description'))
