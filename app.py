from flask import Flask, render_template, request, jsonify
from config import db, cursor

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    mobile = request.form["mobile"]
    course = request.form["course"]

    cursor.execute(
        "INSERT INTO students (name, email, mobile, course) VALUES (%s, %s, %s, %s)",
        (name, email, mobile, course)
    )
    db.commit()

    return "Student Registered Successfully!"

@app.route("/students")
def show_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    return render_template("students.html", students=data)


if __name__ == "__main__":
    app.run(debug=True)