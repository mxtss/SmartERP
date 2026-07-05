from database.db import db

class StockAdjustment(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    product = db.Column(db.String(100))

    old_quantity = db.Column(db.Integer)

    new_quantity = db.Column(db.Integer)

    reason = db.Column(db.String(200))