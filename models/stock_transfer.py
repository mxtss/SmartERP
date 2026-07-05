from database.db import db

class StockTransfer(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    product = db.Column(db.String(100))

    from_location = db.Column(db.String(100))

    to_location = db.Column(db.String(100))

    quantity = db.Column(db.Integer)