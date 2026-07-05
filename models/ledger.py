from database.db import db

class Ledger(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    group = db.Column(db.String(50))

    opening_balance = db.Column(db.Float)

    ledger_type = db.Column(db.String(50))