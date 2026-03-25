from pydantic import ValidationError
from flask import Blueprint, jsonify, request
from models.user import LoginPayload

main_bp = Blueprint('main_bp', __name__)

@main_bp.route('/')
def index():
    return jsonify({'message': 'API Flask funcionando!'})

@main_bp.route('/products')
def get_products():
    return jsonify({'message': 'Lista de produtos!'})

@main_bp.route("/login", methods=["POST"])
def login(): 
    try:
        raw_data = request.get_json()
        user_data = LoginPayload(**raw_data)
    except ValidationError as e: 
        return jsonify({'error': e.errors()}), 400
    except Exception as e: 
        return jsonify({'error': str(e)}), 500

    return jsonify({'message': f'Login realizado com sucesso! {user_data.model_dump_json(indent=4)}'}), 200


@main_bp.route("/products/<int:id_produto>", methods=["GET"])
def get_product(id_produto):
    return jsonify({'message': f'Produto {id_produto}!'})


@main_bp.route("/products/<int:id_produto>", methods=["PUT"])
def update_product(id_produto):
    return jsonify({'message': f'Produto {id_produto} atualizado!'})

@main_bp.route("/products/<int:id_produto>", methods=["DELETE"])
def delete_product(id_produto):
    return jsonify({'message': f'Produto {id_produto} deletado!'})