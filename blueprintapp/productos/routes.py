from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.productos.models import Producto, Categoria

bp_producto = Blueprint('bp_producto', __name__, template_folder='templates')

# ========== PRODUCTOS ==========
@bp_producto.route("/")
def index():
    productos = Producto.query.all()
    return render_template('productos/index.html', productos=productos)

@bp_producto.route("/create", methods=['GET', 'POST'])
def create():
    categorias = Categoria.query.all()
    if request.method == 'GET':
        return render_template('productos/create.html', categorias=categorias)
    elif request.method == 'POST':
        producto = Producto(
            nombre=request.form.get('nombre'),
            precio=float(request.form.get('precio')),
            stock=int(request.form.get('stock')),
            categoria_id=int(request.form.get('categoria_id'))
        )
        db.session.add(producto)
        db.session.commit()
        return redirect(url_for('bp_producto.index'))

@bp_producto.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    producto = Producto.query.get_or_404(id)
    categorias = Categoria.query.all()
    if request.method == 'GET':
        return render_template('productos/edit.html', producto=producto, categorias=categorias)
    elif request.method == 'POST':
        producto.nombre = request.form.get('nombre')
        producto.precio = float(request.form.get('precio'))
        producto.stock = int(request.form.get('stock'))
        producto.categoria_id = int(request.form.get('categoria_id'))
        db.session.commit()
        return redirect(url_for('bp_producto.index'))

@bp_producto.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for('bp_producto.index'))

# ========== CATEGORÍAS ==========
@bp_producto.route("/categorias")
def categorias_index():
    categorias = Categoria.query.all()
    return render_template('productos/categorias_index.html', categorias=categorias)

@bp_producto.route("/categorias/create", methods=['GET', 'POST'])
def categorias_create():
    if request.method == 'GET':
        return render_template('productos/categorias_create.html')
    elif request.method == 'POST':
        categoria = Categoria(
            nombre=request.form.get('nombre'),
            descripcion=request.form.get('descripcion')
        )
        db.session.add(categoria)
        db.session.commit()
        return redirect(url_for('bp_producto.categorias_index'))

@bp_producto.route("/categorias/edit/<int:id>", methods=['GET', 'POST'])
def categorias_edit(id):
    categoria = Categoria.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('productos/categorias_edit.html', categoria=categoria)
    elif request.method == 'POST':
        categoria.nombre = request.form.get('nombre')
        categoria.descripcion = request.form.get('descripcion')
        db.session.commit()
        return redirect(url_for('bp_producto.categorias_index'))

@bp_producto.route("/categorias/delete/<int:id>", methods=['POST'])
def categorias_delete(id):
    categoria = Categoria.query.get_or_404(id)
    db.session.delete(categoria)
    db.session.commit()
    return redirect(url_for('bp_producto.categorias_index'))