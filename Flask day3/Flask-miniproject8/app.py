from flask import Flask, render_template

app = Flask(__name__)

@app.route("/blogs")
def blogs():
    blogs = [
        {
            "title": "Mastering Flask for Web Development",
            "author": "Jane Doe",
            "snippet": "Flask is a micro web framework for Python...",
            "featured": True,
            "image": "https://via.placeholder.com/300x200.png?text=Flask+Blog"
        },
        {
            "title": "CSS Grid vs Flexbox",
            "author": "John Smith",
            "snippet": "When building layouts, Grid and Flexbox offer different strengths...",
            "featured": False,
            "image": "https://via.placeholder.com/300x200.png?text=CSS+Blog"
        },
        {
            "title": "JavaScript Async/Await Explained",
            "author": "Emily White",
            "snippet": "Async/await makes asynchronous code easier to write and read...",
            "featured": True,
            "image": "https://via.placeholder.com/300x200.png?text=JS+Blog"
        }
    ]
    return render_template("blogs.html", blogs=blogs)

if __name__ == "__main__":
    app.run(debug=True)
