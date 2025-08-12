from flask import Flask, render_template

app = Flask(__name__)

@app.route("/menu")
def menu():
    menu_data = {
        "Starters": [
            {"name": "Bruschetta", "price": 5.99, "available": True,
             "image": "https://upload.wikimedia.org/wikipedia/commons/3/3c/Bruschetta-4.jpg"},
            {"name": "Garlic Bread", "price": 3.49, "available": False,
             "image": "https://upload.wikimedia.org/wikipedia/commons/b/bc/Bagna_cauda_con_pane_e_aglio.jpg"},
        ],
        "Mains": [
            {"name": "Grilled Salmon", "price": 14.99, "available": True,
             "image": "https://upload.wikimedia.org/wikipedia/commons/3/3d/Grilled_salmon_with_vegetables.jpg"},
            {"name": "Pasta Carbonara", "price": 11.99, "available": True,
             "image": "https://upload.wikimedia.org/wikipedia/commons/2/23/Spaghetti_alla_Carbonara_%28cropped%29.jpg"},
        ],
        "Desserts": [
            {"name": "Tiramisu", "price": 6.99, "available": True,
             "image": "https://upload.wikimedia.org/wikipedia/commons/5/53/Tiramisu_-_Raffaele_Diomede.jpg"},
            {"name": "Cheesecake", "price": 5.49, "available": False,
             "image": "https://upload.wikimedia.org/wikipedia/commons/7/70/Cheesecake_02.jpg"},
        ]
    }
    return render_template("menu.html", menu=menu_data)

if __name__ == "__main__":
    app.run(debug=True)
