from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    priority = db.Column(db.String(10), default="Medium")
    due_date = db.Column(db.Date, nullable=True)

    @property
    def is_overdue(self):
        return (
            self.due_date is not None
            and self.due_date < date.today()
            and not self.completed
        )
