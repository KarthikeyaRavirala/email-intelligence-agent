from app.core.database import Base, engine
from app.models import user, email

def init_db():
    """
    Initialize the database by creating all tables
    """
    # Import all models here to ensure they are registered
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("Database tables created successfully!")