from database.db import db

class Cheque(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    cheque_number = db.Column(db.String(50))

    bank = db.Column(db.String(100))

    amount = db.Column(db.Float)

    status = db.Column(db.String(30))