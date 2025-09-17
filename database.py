from sqlalchemy import create_engine, Column, Integer, Float, String, Date
from sqlalchemy.orm import sessionmaker
from datetime import datetime, date
from sqlalchemy.ext.declarative import declarative_base
from kivy.utils import platform
from pathlib import Path

print("[database.py] Start of file")

def safe_app_storage_path():
    print("[database.py] Checking platform:", platform)
    try:
        if platform == "android":
            print("[database.py] Importing android.storage")
            from android.storage import app_storage_path
            path = Path(app_storage_path())
            print("[database.py] Got android path:", path)
            return path
    except Exception as e:
        print("[database.py] ERROR getting android path:", e)

    print("[database.py] Falling back to ./data")
    return Path("./data")

def get_db_path(filename="database.db"):
    path = safe_app_storage_path()
    path.mkdir(parents=True, exist_ok=True)
    db_file = str(path / filename)
    print("[database.py] Final DB path:", db_file)
    return db_file

print("[database.py] Setting up SQLAlchemy")
Base = declarative_base()
engine = create_engine(f"sqlite:///{get_db_path()}", echo=False)

Base = declarative_base()

def current_date() -> date:
    now = datetime.utcnow().date()
    return now

class Vault(Base):
    __tablename__ = "vaults"
    vault_id = Column(Integer, primary_key = True)
    vault_name = Column(String, nullable = False)
    vault_amount = Column(Float, default = 0.0)

class Lending(Base):
    __tablename__ = "lendings"
    lending_id = Column(Integer, primary_key = True)
    borrower_name = Column(String, nullable = False)
    amount_lent = Column(Float, default = 0.0)
    limit = Column(Float, default = 1000.0)
    date_lent = Column(Date, default = current_date())
    duration = Column(Integer, default = 0)
    interest = Column(Integer, default = 0)
    status = Column(String, default = "pending")

class Borrowing(Base):
    __tablename__ = "borrowings"
    borrowing_id = Column(Integer, primary_key = True)
    lender_name = Column(String, nullable = False)
    amount_borrowed = Column(Float, default = 0.0)
    limit = Column(Float, default = 1000.0)
    date_borrowed = Column(Date, default = current_date())
    duration = Column(Integer, default = 0)
    interest = Column(Integer, default = 0)
    status = Column(String, default = "pending")

class Expens(Base):
    __tablename__ = "expenses"
    expens_id = Column(Integer, primary_key = True)
    expense_name = Column(String, nullable = False)
    expense_type = Column(String, nullable = False)
    total_amount = Column(Float, default = 0.0)
    occurence_date = Column(Date, default = current_date())
    status = Column(String, default = "pending")

Base.metadata.create_all(bind=engine)
Session = sessionmaker(bind=engine)
session = Session()