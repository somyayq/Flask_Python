from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Student(db.Model):
    """Represents a student record in the database."""

    __tablename__ = "students"

    id      = db.Column(db.Integer, primary_key=True)
    name    = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    grade   = db.Column(db.String(5),   nullable=False)

    def __repr__(self):
        return f"<Student {self.id}: {self.name}>"