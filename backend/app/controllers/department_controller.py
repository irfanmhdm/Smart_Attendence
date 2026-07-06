from flask import request
from app.extensions import db
from app.models.department import Department
from app.utils.response import success_response, error_response


def create_department():
    data = request.get_json()

    code = data.get("code")
    name = data.get("name")
    description = data.get("description")

    # Validation
    if not code or not name:
        return error_response(
            "Department code and name are required.",
            400
        )

    # Check duplicate code
    if Department.query.filter_by(code=code).first():
        return error_response(
            "Department code already exists.",
            409
        )

    # Check duplicate name
    if Department.query.filter_by(name=name).first():
        return error_response(
            "Department name already exists.",
            409
        )

    department = Department(
        code=code,
        name=name,
        description=description
    )

    db.session.add(department)
    db.session.commit()

    return success_response(
        "Department created successfully.",
        department.to_dict(),
        201
    )


def get_departments():
    departments = Department.query.all()

    result = [department.to_dict() for department in departments]

    return success_response(
        f"{len(result)} department(s) found.",
        result
    )


def get_department(department_id):
    department = Department.query.get(department_id)

    if not department:
        return error_response(
            "Department not found.",
            404
        )

    return success_response(
        "Department found.",
        department.to_dict()
    )


def update_department(department_id):
    department = Department.query.get(department_id)

    if not department:
        return error_response(
            "Department not found.",
            404
        )

    data = request.get_json()

    department.code = data.get("code", department.code)
    department.name = data.get("name", department.name)
    department.description = data.get(
        "description",
        department.description
    )

    db.session.commit()

    return success_response(
        "Department updated successfully.",
        department.to_dict()
    )


def delete_department(department_id):
    department = Department.query.get(department_id)

    if not department:
        return error_response(
            "Department not found.",
            404
        )

    db.session.delete(department)
    db.session.commit()

    return success_response(
        "Department deleted successfully."
    )