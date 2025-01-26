from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"  # Database URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'your_secret_key'  # Needed for flash messages

db = SQLAlchemy(app)

class Todo(db.Model):
    SNo = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"{self.SNo} - {self.title}"  # Representation of the Todo item

@app.route("/", methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        title = request.form['title']  # Get the title from the form
        desc = request.form['desc']    # Get the description from the form
        
        todo = Todo(title=title, desc=desc)  # Create a new Todo item
        db.session.add(todo)  # Add the item to the session
        db.session.commit()  # Commit the session to save the item
        flash("Todo item added successfully!")  # Flash message for success

    allTodo = Todo.query.all()  # Query all Todo items
    return render_template("index.html", allTodo=allTodo)  # Render the template with all todos

@app.route("/show")
def show():
    allTodo = Todo.query.all()  # Query all Todo items
    return render_template("show.html", allTodo=allTodo)  # Render a template to display todos


@app.route("/delete/<int:SNo>")
def delete(SNo):
    todo = Todo.query.filter_by(SNo=SNo).first()
    if todo:  # Check if the todo exists
        db.session.delete(todo)                            # TO DELETE THE RECORD...............
        db.session.commit()
        flash("Todo item deleted successfully!")  # Flash message for success
    else:
        flash("Todo item not found!")  # Flash message for error
    return redirect("/")  # Redirect to the home page



@app.route("/update/<int:SNo>", methods=['GET', 'POST'])
def update(SNo):
    todo = Todo.query.filter_by(SNo=SNo).first()  # Fetch the todo item
    if not todo:
        flash("Todo item not found!")  # Flash message for error if not found
        return redirect("/")  # Redirect to the home page

    if request.method == 'POST':
        title = request.form['title']          
        desc = request.form['desc']
        todo.title = title
        todo.desc = desc
        db.session.commit()  # No need to add it again since it's already in the session
        flash("Todo item updated successfully!")  # Flash message for success
        return redirect("/")  # Redirect to the home page
    return render_template("update.html", todo=todo)  # Render update form

if __name__ == "__main__":
    # Create the database tables if they don't exist
    with app.app_context():
        db.create_all()  # This will create the tables in the database
    app.run(debug=True, port=8000)  # Start the Flask application






























    