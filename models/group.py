from database.db import db

class Group(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    nature = db.Column(db.String(50))