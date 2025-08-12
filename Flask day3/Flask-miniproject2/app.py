from flask import Flask, render_template

app = Flask(__name__)

# Sample book data
books = [
    {"name": "The Great Gatsby", "author": "F. Scott Fitzgerald", "image": "book1.jpg"},
    {"name": "To Kill a Mockingbird", "author": "Harper Lee", "image": "book2.jpg"},
    {"name": "1984", "author": "George Orwell", "image": "book3.jpg"}
]

@app.route("/books")
def book_list():
    return render_template("books.html", books=books)

if __name__ == "__main__":
    app.run(debug=True)
