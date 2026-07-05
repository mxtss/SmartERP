from database.db import db

class FundTransfer(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    from_bank = db.Column(db.String(100))

    to_bank = db.Column(db.String(100))

    amount = db.Column(db.Float)