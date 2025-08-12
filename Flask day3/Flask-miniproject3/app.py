from flask import Flask, render_template

app = Flask(__name__)

@app.route("/result")
def result():
    student_name = "Alice Johnson"
    subjects = [
        {"name": "Math", "marks": 95},
        {"name": "Science", "marks": 88},
        {"name": "English", "marks": 78},
        {"name": "History", "marks": 85}
    ]
    
    # Calculate average marks
    avg_marks = sum(sub["marks"] for sub in subjects) / len(subjects)
    
    # Determine grade
    if avg_marks >= 90:
        grade = "A"
    elif avg_marks >= 75:
        grade = "B"
    else:
        grade = "C"
    
    return render_template("result.html", name=student_name, subjects=subjects, grade=grade)

if __name__ == "__main__":
    app.run(debug=True)
