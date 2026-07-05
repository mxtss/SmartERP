from database.db import db

class Unit(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50), nullable=False)

    symbol = db.Column(db.String(20))