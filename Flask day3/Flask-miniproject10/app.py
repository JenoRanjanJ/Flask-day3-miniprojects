from flask import Flask, render_template

app = Flask(__name__)

@app.route("/products")
def products():
    product_list = [
        {
            "name": "Wireless Headphones",
            "price": 49.99,
            "in_stock": True,
            "image": "https://via.placeholder.com/200x200.png?text=Headphones"
        },
        {
            "name": "Smart Watch",
            "price": 89.99,
            "in_stock": True,
            "image": "https://via.placeholder.com/200x200.png?text=Smart+Watch"
        },
        {
            "name": "Gaming Mouse",
            "price": 29.99,
            "in_stock": False,
            "image": "https://via.placeholder.com/200x200.png?text=Gaming+Mouse"
        },
        {
            "name": "Bluetooth Speaker",
            "price": 39.99,
            "in_stock": True,
            "image": "https://via.placeholder.com/200x200.png?text=Speaker"
        }
    ]
    return render_template("products.html", products=product_list)

if __name__ == "__main__":
    app.run(debug=True)
