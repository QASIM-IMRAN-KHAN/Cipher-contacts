import sys

from app.database import SessionLocal
from app.models import User

if len(sys.argv) < 2:
    print("Usage: python make_admin.py <email>")
    sys.exit(1)

db = SessionLocal()
user = db.query(User).filter(User.email == sys.argv[1].lower()).first()

if not user:
    print("No user with that email")
else:
    user.role = "admin"
    db.commit()
    print(f"{user.email} is now admin")

db.close()
