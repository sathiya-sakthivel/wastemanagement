from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Bin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    location = db.Column(db.String(100), nullable=False)
    capacity = db.Column(db.Float, nullable=False)  # e.g., 100 for percentage
    current_level = db.Column(db.Float, default=0.0)  # percentage full
    last_updated = db.Column(db.DateTime, default=db.func.now())

    def __repr__(self):
        return f'<Bin {self.id} at {self.location}>'