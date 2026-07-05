from database.db import db

class Invoice(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    invoice_no = db.Column(db.String(30))

    invoice_type = db.Column(db.String(30))

    customer = db.Column(db.String(100))

    product = db.Column(db.String(100))

    quantity = db.Column(db.Integer)

    price = db.Column(db.Float)

    gst = db.Column(db.Float)

    total = db.Column(db.Float)