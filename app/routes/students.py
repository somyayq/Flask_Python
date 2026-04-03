from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..models import db, Student

# All student-related routes live under this blueprint
students_bp = Blueprint("students", __name__)


# ── READ — list all students ────────────────────────────────────────────────
@students_bp.route("/")
def index():
    students = Student.query.order_by(Student.id).all()
    return render_template("students/index.html", students=students)


# ── CREATE — add a new student ──────────────────────────────────────────────
@students_bp.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        student = Student(
            name    = request.form["name"].strip(),
            subject = request.form["subject"].strip(),
            grade   = request.form["grade"],
        )
        db.session.add(student)
        db.session.commit()
        flash(f'"{student.name}" added successfully!', "success")
        return redirect(url_for("students.index"))

    return render_template("students/form.html", student=None, action="Add")


# ── UPDATE — edit an existing student ──────────────────────────────────────
@students_bp.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit(student_id):
    student = Student.query.get_or_404(student_id)

    if request.method == "POST":
        student.name    = request.form["name"].strip()
        student.subject = request.form["subject"].strip()
        student.grade   = request.form["grade"]
        db.session.commit()
        flash(f'"{student.name}" updated successfully!', "success")
        return redirect(url_for("students.index"))

    return render_template("students/form.html", student=student, action="Edit")


# ── DELETE — remove a student ───────────────────────────────────────────────
@students_bp.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    flash(f'"{student.name}" deleted.', "info")
    return redirect(url_for("students.index"))