from flask import Flask, render_template

app = Flask(__name__)

@app.route("/team")
def team():
    team_members = [
        {
            "name": "Alice Johnson",
            "role": "Team Lead",
            "photo": "https://via.placeholder.com/200x200.png?text=Alice"
        },
        {
            "name": "Bob Smith",
            "role": "Developer",
            "photo": "https://via.placeholder.com/200x200.png?text=Bob"
        },
        {
            "name": "Charlie Brown",
            "role": "UI/UX Designer",
            "photo": "https://via.placeholder.com/200x200.png?text=Charlie"
        },
        {
            "name": "Diana Prince",
            "role": "QA Engineer",
            "photo": "https://via.placeholder.com/200x200.png?text=Diana"
        }
    ]
    return render_template("team.html", team=team_members)

if __name__ == "__main__":
    app.run(debug=True)
