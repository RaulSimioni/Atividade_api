from flask import Flask, request, jsonify

app = Flask(__name__)

produtos = [
    {"id": 1, "nome": "Smartphone X", "descricao": "Tela AMOLED, 128GB", "preco": 1500.00, "categoria": "Eletrônicos"},
    {"id": 2, "nome": "Camiseta Algodão", "descricao": "Tamanho M, cor preta", "preco": 59.90, "categoria": "Vestuário"},
    {"id": 3, "nome": "Livro Python", "descricao": "Guia completo para iniciantes", "preco": 89.50, "categoria": "Livros"},
]

next_id = 4

@app.route('/produtos', methods=['POST'])
def create_produto():
    global next_id
    data = request.get_json()
    
    if not data or 'nome' not in data or 'preco' not in data:
        return jsonify({"erro": "Dados inválidos. 'nome' e 'preco' são obrigatórios."}), 400

    try:
        preco = float(data['preco'])
    except ValueError:
        return jsonify({"erro": "O campo 'preco' deve ser um número."}), 400

    new_produto = {
        "id": next_id,
        "nome": data['nome'],
        "descricao": data.get('descricao', 'Sem descrição'),
        "preco": preco,
        "categoria": data.get('categoria', 'Geral')
    }
    produtos.append(new_produto)
    next_id += 1
    return jsonify(new_produto), 201

@app.route('/produtos', methods=['GET'])
def get_all_produtos():
    return jsonify(produtos)

@app.route('/produtos/<int:produto_id>', methods=['GET'])
def get_produto_by_id(produto_id):
    produto = next((p for p in produtos if p["id"] == produto_id), None)
    if produto:
        return jsonify(produto)
    return jsonify({"erro": "Produto não encontrado"}), 404

@app.route('/produtos/search', methods=['GET'])
def search_produtos():
    categoria = request.args.get('categoria')
    
    if categoria:
        filtered_produtos = [p for p in produtos if p.get("categoria", "").lower() == categoria.lower()]
        return jsonify(filtered_produtos)
    
    return jsonify({"erro": "Parâmetro 'categoria' de filtro ausente."}), 400

@app.route('/produtos/<int:produto_id>', methods=['DELETE'])
def delete_produto(produto_id):
    global produtos
    initial_length = len(produtos)
    produtos = [p for p in produtos if p["id"] != produto_id]
    
    if len(produtos) < initial_length:
        return jsonify({"mensagem": f"Produto com ID {produto_id} apagado com sucesso."}), 200
    return jsonify({"erro": "Produto não encontrado"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)