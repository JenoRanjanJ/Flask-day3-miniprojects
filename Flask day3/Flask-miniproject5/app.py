from flask import Flask, render_template

app = Flask(__name__)

@app.route("/jobs")
def jobs():
    job_list = [
        {"title": "Software Engineer", "company": "Google", "remote": True, "logo": "google.png"},
        {"title": "Data Analyst", "company": "Microsoft", "remote": False, "logo": "microsoft.png"},
        {"title": "Cloud Architect", "company": "Amazon", "remote": True, "logo": "amazon.png"},
    ]
    return render_template("jobs.html", jobs=job_list)

if __name__ == "__main__":
    app.run(debug=True)
