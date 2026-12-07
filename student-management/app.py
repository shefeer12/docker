from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Arun", "course": "DevOps"},
    {"id": 2, "name": "Rahul", "course": "Python"},
    {"id": 3, "name": "Anu", "course": "Linux"}
]

@app.route("/")
def home():
    html = "<h1>Student Management App</h1>"
    html += "<h2>Student List</h2>"

    for student in students:
        html += f"<p>{student['id']}. {student['name']} - {student['course']}</p>"

    return html

@app.route("/about")
def about():
    return "This is my second Python Docker project!"

@app.route("/health")
def health():
    return jsonify(status="healthy")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
