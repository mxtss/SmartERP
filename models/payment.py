from database.db import db

class Payment(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    ledger = db.Column(db.String(100))

    purpose = db.Column(db.String(200))

    amount = db.Column(db.Float)