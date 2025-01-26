from flask import Flask, render_template, request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"  # Database URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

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
        db.session.delete(todo)
        db.session.commit()
    return redirect("/")  # Redirect to the home page
   



@app.route("/update")
def update():
    allTodo = Todo.query.all()
    print(allTodo)






if __name__ == "__main__":
    # Create the database tables if they don't exist
    with app.app_context():
        db.create_all()  # This will create the tables in the database
    app.run(debug=True, port=8000)  # Start the Flask application