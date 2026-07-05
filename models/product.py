from database.db import db

class Product(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    sku = db.Column(db.String(50))

    hsn = db.Column(db.String(30))

    category = db.Column(db.String(100))

    stock_group = db.Column(db.String(100))

    unit = db.Column(db.String(50))

    quantity = db.Column(db.Integer)

    purchase_price = db.Column(db.Float)

    price = db.Column(db.Float)      # Selling Price

    gst = db.Column(db.Float)

    reserved = db.Column(db.Integer, default=0)

    damaged = db.Column(db.Integer, default=0)

    reorder_level = db.Column(db.Integer, default=10)