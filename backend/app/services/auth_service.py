from werkzeug.security import generate_password_hash
from app.extensions import db
from app.models.user import User


def create_default_admin():
    admin = User.query.filter_by(
        email="admin@smartattendance.com"
    ).first()

    if admin:
        return

    admin = User(
        full_name="System Administrator",
        email="admin@smartattendance.com",
        password=generate_password_hash("Admin@123"),
        role="admin"
    )

    db.session.add(admin)
    db.session.commit()

    print("✅ Default admin created.")