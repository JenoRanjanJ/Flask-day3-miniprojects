from flask import Flask, render_template

app = Flask(__name__)

# Sample data
name = "Jeno Ranjan"
skills = ["Python", "Flask", "HTML", "CSS", "JavaScript"]
projects = [
    {"title": "Portfolio Website", "description": "Personal website showcasing skills and projects."},
    {"title": "E-commerce Store", "description": "Online store built with Flask and Stripe integration."},
    {"title": "Blog Platform", "description": "Multi-user blog application with authentication."}
]
available_for_hire = True

@app.route("/")
def home():
    return render_template("home.html", name=name, skills=skills, available=available_for_hire)

@app.route("/about")
def about():
    return render_template("about.html", name=name)

@app.route("/projects")
def projects_page():
    return render_template("projects.html", projects=projects)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
