from flask import Flask, render_template, request, redirect, url_for
from models import db, Todo
from datetime import datetime


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    filter_type = request.args.get('filter', 'all')

    if filter_type == 'completed':
        todos = Todo.query.filter_by(completed=True).all()
    elif filter_type == 'pending':
        todos = Todo.query.filter_by(completed=False).all()
    elif filter_type in ['High', 'Medium', 'Low']:
        todos = Todo.query.filter_by(priority=filter_type).all()
    else:
        todos = Todo.query.all()

    return render_template('index.html', todos=todos)


@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    priority = request.form.get('priority')
    due_date_raw = request.form.get('due_date')

    due_date = (
        datetime.strptime(due_date_raw, "%Y-%m-%d").date()
        if due_date_raw else None
    )

    if title:
        todo = Todo(
            title=title,
            priority=priority,
            due_date=due_date
        )
        db.session.add(todo)
        db.session.commit()

    return redirect(url_for('index'))



@app.route('/complete/<int:id>')
def complete(id):
    todo = Todo.query.get_or_404(id)
    todo.completed = not todo.completed
    db.session.commit()
    return redirect(url_for('index'))


@app.route('/delete/<int:id>')
def delete(id):
    todo = Todo.query.get_or_404(id)
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
