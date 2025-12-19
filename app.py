import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# This finds exactly where your app.py is sitting right now (C:\Flask_Work)
basedir = os.path.abspath(os.path.dirname(__file__))

# We are putting the database directly in C:\Flask_Work\reading_tracker.db
# This removes the need for a 'data' folder entirely
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///my_books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20)) # 'Read' or 'Wishlist'

# Create the database
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    all_books = Book.query.all()
    return render_template('index.html', books=all_books) # This 'books' must match the html
@app.route('/page1')
def page1():
    # Show Library
    books = Book.query.filter_by(status='Read').all()
    return render_template('page1.html', books=books)

@app.route('/page2')
def page2():
    # Show Wishlist
    books = Book.query.filter_by(status='Wishlist').all()
    return render_template('page2.html', books=books)

@app.route('/add', methods=['POST'])
def add_book():
    title = request.form.get('title')
    author = request.form.get('author')
    status = request.form.get('status')
    
    new_book = Book(title=title, author=author, status=status)
    db.session.add(new_book)
    db.session.commit()
    return redirect(url_for('index'))
@app.route('/delete/<int:id>')
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)