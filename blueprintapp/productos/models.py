from blueprintapp.app import db

class Categoria(db.Model):
    __tablename__ = "categorias"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)
    descripcion = db.Column(db.String(200))
    
    productos = db.relationship('Producto', back_populates='categoria', lazy=True)
    
    def __repr__(self):
        return f"<Categoria: {self.nombre}>"

class Producto(db.Model):
    __tablename__ = "productos"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'), nullable=False)
    
    categoria = db.relationship('Categoria', back_populates='productos')
    
    def __repr__(self):
        return f"<Producto: {self.nombre} - ${self.precio}>"