from database.db import db

class CreditNote(db.Model):

    id=db.Column(db.Integer,primary_key=True)

    customer=db.Column(db.String(100))

    product=db.Column(db.String(100))

    quantity=db.Column(db.Integer)

    reason=db.Column(db.String(300))