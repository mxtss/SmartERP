from database.db import db

class Sale(db.Model):

    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)

    customer = db.Column(db.String(100), nullable=False)

    product = db.Column(db.String(100), nullable=False)

    quantity = db.Column(db.Integer, nullable=False)

    price = db.Column(db.Float, nullable=False)