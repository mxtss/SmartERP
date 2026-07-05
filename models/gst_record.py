from database.db import db

class GSTRecord(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    invoice_no = db.Column(db.String(30))

    taxable_amount = db.Column(db.Float)

    cgst = db.Column(db.Float)

    sgst = db.Column(db.Float)

    igst = db.Column(db.Float)

    total_tax = db.Column(db.Float)