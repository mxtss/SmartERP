from database.db import db

class Receipt(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    customer = db.Column(db.String(100))

    purpose = db.Column(db.String(200))

    amount = db.Column(db.Float)