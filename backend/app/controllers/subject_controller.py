from flask import request
from app.extensions import db
from app.models.subject import Subject
from app.models.department import Department
from app.utils.response import success_response, error_response


def create_subject():
    data = request.get_json()

    code = data.get("code")
    name = data.get("name")
    semester = data.get("semester")
    department_id = data.get("department_id")

    if not code or not name or not semester or not department_id:
        return error_response(
            "Code, name, semester and department are required.",
            400
        )

    if Subject.query.filter_by(code=code).first():
        return error_response(
            "Subject code already exists.",
            409
        )

    department = Department.query.get(department_id)

    if not department:
        return error_response(
            "Department not found.",
            404
        )

    subject = Subject(
        code=code,
        name=name,
        semester=semester,
        department_id=department_id
    )

    db.session.add(subject)
    db.session.commit()

    return success_response(
        "Subject created successfully.",
        subject.to_dict(),
        201
    )


def get_subjects():
    subjects = Subject.query.all()

    result = [subject.to_dict() for subject in subjects]

    return success_response(
        f"{len(result)} subject(s) found.",
        result
    )

def get_subject(subject_id):
    subject = Subject.query.get(subject_id)

    if not subject:
        return error_response(
            "Subject not found.",
            404
        )

    return success_response(
        "Subject found.",
        subject.to_dict()
    )

def update_subject(subject_id):
    subject = Subject.query.get(subject_id)

    if not subject:
        return error_response(
            "Subject not found.",
            404
        )

    data = request.get_json()

    if "department_id" in data:
        department = Department.query.get(data["department_id"])

        if not department:
            return error_response(
                "Department not found.",
                404
            )

        subject.department_id = data["department_id"]

    subject.code = data.get("code", subject.code)
    subject.name = data.get("name", subject.name)
    subject.semester = data.get("semester", subject.semester)

    db.session.commit()

    return success_response(
        "Subject updated successfully.",
        subject.to_dict()
    )

def delete_subject(subject_id):
    subject = Subject.query.get(subject_id)

    if not subject:
        return error_response(
            "Subject not found.",
            404
        )

    db.session.delete(subject)
    db.session.commit()

    return success_response(
        "Subject deleted successfully."
    )