from database.db import db

class Journal(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    debit = db.Column(db.String(100))

    credit = db.Column(db.String(100))

    amount = db.Column(db.Float)

    narration = db.Column(db.String(300))