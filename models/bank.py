from database.db import db

class Bank(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    bank_name = db.Column(db.String(100))

    account_number = db.Column(db.String(50))

    ifsc = db.Column(db.String(30))

    balance = db.Column(db.Float)