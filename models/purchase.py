from database.db import db

class Purchase(db.Model):

    __tablename__ = "purchases"

    id = db.Column(db.Integer, primary_key=True)

    supplier = db.Column(db.String(100), nullable=False)

    product = db.Column(db.String(100), nullable=False)

    quantity = db.Column(db.Integer, nullable=False)

    price = db.Column(db.Float, nullable=False)