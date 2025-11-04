from flask import Blueprint, request, jsonify
from models import db, Juego

api_bp = Blueprint('api', __name__)

# Obtener todos los juegos
@api_bp.route('/api/juegos', methods=['GET'])
def get_juegos():
    juegos = Juego.query.all()
    lista = []
    for juego in juegos:
        lista.append({
            'id': juego.id,
            'nombre': juego.nombre,
            'descripcion': juego.descripcion,
            'precio': juego.precio
        })
    return jsonify(lista), 200


# Obtener un juego por ID
@api_bp.route('/api/juegos/<int:id>', methods=['GET'])
def get_juego(id):
    juego = Juego.query.get_or_404(id)
    return jsonify({
        'id': juego.id,
        'nombre': juego.nombre,
        'descripcion': juego.descripcion,
        'precio': juego.precio
    }), 200


# Crear un nuevo juego
@api_bp.route('/api/juegos', methods=['POST'])
def crear_juego():
    data = request.get_json()
    nuevo = Juego(
        nombre=data.get('nombre'),
        descripcion=data.get('descripcion'),
        precio=data.get('precio')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({'mensaje': 'Juego creado correctamente'}), 201


# Actualizar un juego existente
@api_bp.route('/api/juegos/<int:id>', methods=['PUT'])
def actualizar_juego(id):
    juego = Juego.query.get_or_404(id)
    data = request.get_json()

    juego.nombre = data.get('nombre', juego.nombre)
    juego.descripcion = data.get('descripcion', juego.descripcion)
    juego.precio = data.get('precio', juego.precio)

    db.session.commit()
    return jsonify({'mensaje': 'Juego actualizado correctamente'}), 200


# Eliminar un juego
@api_bp.route('/api/juegos/<int:id>', methods=['DELETE'])
def eliminar_juego(id):
    juego = Juego.query.get_or_404(id)
    db.session.delete(juego)
    db.session.commit()
    return jsonify({'mensaje': 'Juego eliminado correctamente'}), 200
