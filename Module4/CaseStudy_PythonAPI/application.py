from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
import json
from pathlib import Path


app = Flask(__name__)

@app.route('/')
def index():
    return "Hello!"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(80), unique=True, nullable=False)
    author = db.Column(db.String(80), nullable=False)
    publisher = db.Column(db.String(80), nullable=False)

    def __repr__(self):
        return f"{self.book_name} - {self.author} - {self.publisher}"

def seed_books():
    data_path = Path(__file__).with_name("book_data.json")
    with data_path.open(encoding="utf-8") as file:
        books = json.load(file)
        
        for book in books:
            exists = Book.query.filter_by(book_name=book["book_name"]).first()
            if not exists:
                db.session.add(Book(
                    book_name=book["book_name"],
                    author=book["author"],
                    publisher=book["publisher"],
                ))
                
        db.session.commit()


@app.route('/books')
def get_books():
    books = Book.query.all()

    output = []
    for book in books:
        book_data = {'name': book.book_name, 'author': book.author, 'publisher': book.publisher}

        output.append(book_data)

    return {"books": output}


@app.route('/books/<id>')
def get_book(id):
    book = Book.query.get_or_404(id)
    return {"name": book.book_name, "author": book.author, "publisher": book.publisher}


@app.route('/books/<id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get_or_404(id)
    data = request.get_json(silent=True)
    required_fields = ('name', 'author', 'publisher')

    if not isinstance(data, dict) or not all(
        isinstance(data.get(field), str) for field in required_fields
    ):
        return {"error": "Expected JSON with name, author, and publisher strings"}, 400

    existing_book = Book.query.filter_by(book_name=data['name']).first()
    if existing_book is not None and existing_book.id != book.id:
        return {"error": "A book with that name already exists"}, 409

    book.book_name = data['name']
    book.author = data['author']
    book.publisher = data['publisher']
    db.session.commit()

    return {"name": book.book_name, "author": book.author, "publisher": book.publisher}


@app.route('/books', methods=['POST'])
def add_book():
    book = Book(book_name=request.json['name'],
                author=request.json['author'],
                publisher=request.json['publisher'])
    db.session.add(book)
    db.session.commit()
    return {'id': book.id}


@app.route('/books/<id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get(id)
    if book is None:
        return {"error": "not found"}
    db.session.delete(book)
    db.session.commit()
    return {"message": "yeet!@"}


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_books()
    
    app.run(debug=True, port=5057)

