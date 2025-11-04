from flask import render_template, request, redirect, url_for, jsonify
from models import db, Juego


def init_routes(app):
    @app.route('/')
    def juegos():
        juegos = Juego.query.all()
        return render_template('juegos.html', juegos=juegos)
    
    @app.route('/guardar_juego', methods=['GET', 'POST'])
    def guardar_juego():
        if request.method == 'POST':
            nombre = request.form['nombre']
            descripcion = request.form['descripcion']
            precio = float(request.form['precio'])
            
            nuevo_juego = Juego(nombre=nombre, descripcion=descripcion, precio=precio)
            db.session.add(nuevo_juego)
            db.session.commit()
            
            return redirect('/')
        
        return render_template('agregar_juego.html')
    
    @app.route('/eliminar/<int:id>')
    def eliminar_juego(id):
        juego = Juego.query.get_or_404(id)
        db.session.delete(juego)
        db.session.commit()
        return redirect('/')
    
    @app.route('/editar/<int:id>', methods=['GET', 'POST'])
    def editar(id):
        juego = Juego.query.get_or_404(id)
        
        if request.method == 'POST':
            juego.nombre = request.form['nombre']
            juego.descripcion = request.form['descripcion']
            juego.precio = float(request.form['precio'])
            
            db.session.commit()
            return redirect('/')
        
            return direct(url_for('juegos'))    
        
        return render_template('editar_juego.html', juego=juego)


    @app.route('/juego/<int:id>')
    def get_juego(id):
        juegos = {"id": 1, "nombre": "The Legend of Zelda", "descripcion": "Aventura", "precio": 59.99}
        query =request.args.get("query")
        if query:
            juegos["query"] = query
        return jsonify(juegos), 200   
    
    @app.route('/juegos', methods=['POST'])
    def crear_juego():
        data = request.get_json()
        
        return jsonify(data), 201

            
