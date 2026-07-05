from database.db import db

class Company(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    address = db.Column(db.String(200))

    gst = db.Column(db.String(30))

    financial_year = db.Column(db.String(20))

    phone = db.Column(db.String(20))

    state = db.Column(db.String(50))