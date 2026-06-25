from flask import Flask, jsonify, request

app = Flask(__name__)

clientes = {
    101: {"id":101, "nombre": "Carlos Ramos", "saldo": 150.50},
    102: {"id":102, "nombre": "Glenda Flores", "saldo": 320.00}
}

@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "Bienvenido a la API de clientes",
        "version":"1.0",
        "endpoints": ["/clientes","/clientes/<id>"]
        })
    
@app.get("/clientes")
def obtener_clientes():
    return jsonify(list(clientes.values()))


@app.get("/clientes/<int:id>")
def obtener_cliente(id):
    cliente = clientes.get(id)
    if cliente:
        return jsonify(cliente)
    return jsonify({"error": "Cliente no encontrado"}), 404

@app.post("/clientes")
def agregar_cliente():
    nuevo_cliente = request.get_json()
    if not nuevo_cliente or "nombre" not in nuevo_cliente:
        return jsonify({"error": "El campo nombre es obligatorio"}), 400
    
    id_cliente = max(clientes.keys(), default=100) + 1
    if id_cliente in clientes:
        return jsonify({"error": "Cliente ya existe"}), 400
    
    nuevo_cliente["id"] = id_cliente
    clientes[id_cliente] = nuevo_cliente
    return jsonify(nuevo_cliente), 201

if __name__ == "__main__":
    app.run(debug=True)