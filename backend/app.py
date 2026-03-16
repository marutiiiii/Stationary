
from flask import Flask, request, jsonify
import os

from import_books import import_books
from import_students import import_students
from database import supabase   # supabase connection file


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ------------------------------
# HOME ROUTE
# ------------------------------

@app.route("/")
def home():
    return {"message": "Inventory Backend Running"}


# ------------------------------
# UPLOAD BOOK MASTER EXCEL
# ------------------------------

@app.route("/upload-books", methods=["POST"])
def upload_books():

    file = request.files["file"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(path)

    import_books(path)

    return {"message": "Books imported successfully"}


# ------------------------------
# UPLOAD STUDENTS EXCEL
# ------------------------------

@app.route("/upload-students", methods=["POST"])
def upload_students():

    file = request.files["file"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(path)

    import_students(path)

    return {"message": "Students imported successfully"}


# ------------------------------
# FETCH BOOKS FOR A STANDARD
# ------------------------------

@app.route("/student-books/<int:standard_id>")
def student_books(standard_id):

    result = supabase.table("book_sets") \
        .select("qty,rate,books(book_name)") \
        .eq("standard_id", standard_id) \
        .execute()

    return jsonify(result.data)


# ------------------------------
# CALCULATE TOTAL PRICE
# ------------------------------

@app.route("/student-total/<int:standard_id>")
def student_total(standard_id):

    books = supabase.table("book_sets") \
        .select("qty,rate") \
        .eq("standard_id", standard_id) \
        .execute()

    total = 0

    for book in books.data:
        total += book["qty"] * book["rate"]

    return {"total_price": total}

@app.route("/add-student", methods=["POST"])
def add_student():

    data = request.json

    name = data["name"]
    standard = data["standard"]

    result = supabase.table("students").insert({
        "student_name": name,
        "standard_id": standard
    }).execute()

    return {"message": "Student added successfully", "data": result.data}

# ------------------------------
# RUN SERVER
# ------------------------------

if __name__ == "__main__":
    app.run(debug=True)
