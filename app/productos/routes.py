from flask import request, render_template, redirect, url_for, Blueprint
from app import db
from app.productos.models import Producto

bp_productos = Blueprint('bp_productos', __name__, template_folder='templates')

@bp_productos.route("/")
def index():
    productos = Producto.query.all()
    return render_template('producto/index.html', productos=productos)

@bp_productos.route("/create", methods=['GET', 'POST'])
def create():
    if request.method == 'GET':
        return render_template('producto/create.html')
    nombre = request.form.get('nombre')
    precio = request.form.get('precio')
    stock = request.form.get('stock')
    db.session.add(Producto(nombre=nombre, precio=precio, stock=stock))
    db.session.commit()
    return redirect(url_for('bp_productos.index'))

@bp_productos.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    producto = Producto.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('producto/edit.html', producto=producto)
    producto.nombre = request.form.get('nombre')
    producto.precio = request.form.get('precio')
    producto.stock = request.form.get('stock')
    db.session.commit()
    return redirect(url_for('bp_productos.index'))

@bp_productos.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for('bp_productos.index'))