from flask import Flask ,request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from datetime import date


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:#kamsika#2007@localhost/api_sys"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    joined_date = db.Column(db.Date, nullable=False)
    is_active = db.Column(db.Boolean, default=True)

class Course(db.Model):
    __tablename__ = 'courses'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_title = db.Column(db.String(100), unique=True, nullable=False)
    course_fee = db.Column(db.Float, nullable=False)
    duration_months = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=True)
    is_available = db.Column(db.Boolean, default=True)
    

@app.route("/")
def home():
    return "Flask + MySQL Connected"


@app.route("/students", methods=["POST"])
def create_student():

    data = request.get_json()

    student = Student(
        full_name=data["full_name"],
        email=data["email"],
        age=data["age"],
        joined_date=date.today()
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({
        "message": "Student created successfully"
    })

@app.route("/courses", methods=["POST"])
def create_course():
    data = request.get_json()

    course = Course(
        course_title=data["course_title"],
        course_fee=float(data["course_fee"]),
        duration_months=int(data["duration_months"]),
        description=data.get("description")
    )

    db.session.add(course)
    db.session.commit()

    return jsonify({"message": "Course created successfully"}), 201

@app.route("/courses", methods=["GET"])
def get_courses():
    courses = Course.query.all()

    return jsonify([
        {
            "id": c.id,
            "course_title": c.course_title,
            "course_fee": c.course_fee,
            "duration_months": c.duration_months,
            "description": c.description,
            "is_available": c.is_available
        }
        for c in courses
    ])

if __name__ == "__main__":
    try:
        with app.app_context():
            db.create_all()
            db.session.execute(text("SELECT 1"))
            print("SUCCESS: Database Connected Successfully")

    except Exception as e:
        print("ERROR: Database Connection Failed")
        print(e)

    app.run(debug=True)