from database.db import db

class Contra(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    from_account = db.Column(db.String(100))

    to_account = db.Column(db.String(100))

    amount = db.Column(db.Float)