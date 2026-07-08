from flask import Blueprint

from app.controllers.subject_controller import (
    create_subject,
    get_subjects
)

subject_bp = Blueprint("subject", __name__)

subject_bp.route(
    "/subjects",
    methods=["POST"]
)(create_subject)

subject_bp.route(
    "/subjects",
    methods=["GET"]
)(get_subjects)

from app.controllers.subject_controller import (
    create_subject,
    get_subjects,
    get_subject,
    update_subject,delete_subject

)

subject_bp.route(
    "/subjects/<int:subject_id>",
    methods=["GET"]
)(get_subject)

subject_bp.route(
    "/subjects/<int:subject_id>",
    methods=["PUT"]
)(update_subject)

subject_bp.route(
    "/subjects/<int:subject_id>",
    methods=["DELETE"]
)(delete_subject)