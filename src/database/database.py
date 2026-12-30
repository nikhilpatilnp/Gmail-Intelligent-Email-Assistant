
"""
Gmail Intelligent Email Assistant
SQLite Database Configuration and Email Analysis Model
"""

from pathlib import Path
from datetime import datetime
import json

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    inspect
)

from sqlalchemy.orm import declarative_base, sessionmaker


# --------------------------------------------------
# 1. DATABASE CONFIGURATION
# --------------------------------------------------

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Create data directory if it does not exist
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# SQLite database file
DATABASE_PATH = DATA_DIR / "email_assistant.db"

# Database connection URL
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Base class for database models
Base = declarative_base()

# Database session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# --------------------------------------------------
# 2. EMAIL ANALYSIS TABLE
# --------------------------------------------------

class EmailAnalysis(Base):

    __tablename__ = "email_analysis"

    id = Column(Integer, primary_key=True, index=True)

    # Gmail email ID
    email_id = Column(String, unique=True, nullable=False, index=True)

    # Email information
    sender = Column(String)
    subject = Column(Text)

    # AI analysis results
    importance = Column(String)
    urgency = Column(String)
    summary = Column(Text)
    action_items = Column(Text)
    requires_reply = Column(Boolean)

    # Processing timestamp
    processed_at = Column(
        DateTime,
        default=datetime.utcnow
    )


# --------------------------------------------------
# 3. CREATE DATABASE TABLES
# --------------------------------------------------

def create_database():

    Base.metadata.create_all(bind=engine)

    print("Database initialized successfully!")
    print("Database location:", DATABASE_PATH)


# --------------------------------------------------
# 4. VERIFY DATABASE
# --------------------------------------------------

def verify_database():

    inspector = inspect(engine)

    tables = inspector.get_table_names()

    print("\nDatabase Tables:")

    for table in tables:
        print("-", table)

    print("\nEmail Analysis Table Columns:")

    columns = inspector.get_columns("email_analysis")

    for column in columns:
        print(column["name"], "->", column["type"])


# --------------------------------------------------
# 5. SAVE EMAIL ANALYSIS
# --------------------------------------------------

def save_email_analysis(analysis):

    session = SessionLocal()

    try:

        # Check whether this email already exists
        existing_email = session.query(EmailAnalysis).filter_by(
            email_id=analysis["email_id"]
        ).first()

        # Convert action items list into JSON text
        action_items_json = json.dumps(
            analysis.get("action_items", [])
        )

        if existing_email:

            # Update existing record
            existing_email.sender = analysis.get("sender")
            existing_email.subject = analysis.get("subject")
            existing_email.importance = analysis.get("importance")
            existing_email.urgency = analysis.get("urgency")
            existing_email.summary = analysis.get("summary")
            existing_email.action_items = action_items_json
            existing_email.requires_reply = analysis.get("requires_reply")
            existing_email.processed_at = datetime.utcnow()

        else:

            # Create a new record
            new_email = EmailAnalysis(
                email_id=analysis["email_id"],
                sender=analysis.get("sender"),
                subject=analysis.get("subject"),
                importance=analysis.get("importance"),
                urgency=analysis.get("urgency"),
                summary=analysis.get("summary"),
                action_items=action_items_json,
                requires_reply=analysis.get("requires_reply")
            )

            session.add(new_email)

        # Save changes permanently
        session.commit()

        print("Email analysis saved successfully!")

        return True

    except Exception as error:

        session.rollback()

        print("Database error:", error)

        return False

    finally:

        session.close()


# --------------------------------------------------
# 6. GET EMAIL ANALYSIS
# --------------------------------------------------

def get_email_analysis(email_id):

    session = SessionLocal()

    try:

        # Search for the email using Gmail ID
        email = session.query(EmailAnalysis).filter_by(
            email_id=email_id
        ).first()

        # Check whether email exists
        if email is None:

            print("Email analysis not found.")

            return None

        # Convert database record into Python dictionary
        result = {
            "email_id": email.email_id,
            "sender": email.sender,
            "subject": email.subject,
            "importance": email.importance,
            "urgency": email.urgency,
            "summary": email.summary,

            # Convert JSON text back into Python list
            "action_items": json.loads(email.action_items or "[]"),

            "requires_reply": email.requires_reply,
            "processed_at": email.processed_at
        }

        return result

    except Exception as error:

        print("Database retrieval error:", error)

        return None

    finally:

        session.close()


# --------------------------------------------------
# 7. GET ALL EMAIL ANALYSES
# --------------------------------------------------

def get_all_email_analyses():

    session = SessionLocal()

    try:

        # Retrieve all email records
        emails = session.query(EmailAnalysis).order_by(
            EmailAnalysis.processed_at.desc()
        ).all()

        # Store all records in a list
        results = []

        for email in emails:

            result = {
                "email_id": email.email_id,
                "sender": email.sender,
                "subject": email.subject,
                "importance": email.importance,
                "urgency": email.urgency,
                "summary": email.summary,
                "action_items": json.loads(
                    email.action_items or "[]"
                ),
                "requires_reply": email.requires_reply,
                "processed_at": email.processed_at
            }

            results.append(result)

        return results

    except Exception as error:

        print("Database retrieval error:", error)

        return []

    finally:

        session.close()
if __name__ == "__main__":

    create_database()

    print("\nRetrieving All Saved Emails")
    print("=" * 50)

    results = get_all_email_analyses()

    print("Total saved emails:", len(results))

    for index, email in enumerate(results, start=1):

        print(f"\nEmail {index}")
        print("Subject:", email["subject"])
        print("Importance:", email["importance"])
        print("Urgency:", email["urgency"])
        print("Action Items:", email["action_items"])