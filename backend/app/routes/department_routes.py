from flask import Blueprint
from app.controllers.department_controller import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department
)

department_bp = Blueprint("department", __name__)

department_bp.route(
    "/departments",
    methods=["POST"]
)(create_department)

department_bp.route(
    "/departments",
    methods=["GET"]
)(get_departments)

department_bp.route(
    "/departments/<int:department_id>",
    methods=["GET"]
)(get_department)

department_bp.route(
    "/departments/<int:department_id>",
    methods=["PUT"]
)(update_department)

department_bp.route(
    "/departments/<int:department_id>",
    methods=["DELETE"]
)(delete_department)