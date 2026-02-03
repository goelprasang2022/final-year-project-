from app.core.database import SessionLocal, engine, Base

from app.models.user import User, UserRole
from app.models.exam import Exam, ExamAttempt
from app.models.proctoring import ProctoringLog
from app.models.blockchain import BlockchainBlock

from app.core.security import get_password_hash
import sys
import os

# Add backend to path
sys.path.append(os.getcwd())

def create_user():
    # Ensure tables exist
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    email = "admin@example.com"
    password = "password123"
    
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        print(f"User {email} already exists.")
        return

    user = User(
        full_name="Admin User",
        email=email,
        hashed_password=get_password_hash(password),
        role=UserRole.ADMIN,
        is_active=True
    )
    db.add(user)
    db.commit()
    print(f"Created user: {email} / {password}")

if __name__ == "__main__":
    create_user()
