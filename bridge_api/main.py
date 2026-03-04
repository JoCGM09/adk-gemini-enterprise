import os
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# Database configuration
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "")
DB_NAME = os.getenv("DB_NAME", "hacienda_db")
INSTANCE_CONNECTION_NAME = os.getenv("INSTANCE_CONNECTION_NAME")

# Using the Cloud SQL Python Connector is recommended for Cloud Run,
# but for simplicity in this bridge, we'll use a standard connection string
# that Cloud Run handles via the Unix socket if INSTANCE_CONNECTION_NAME is provided.
if INSTANCE_CONNECTION_NAME:
    DATABASE_URL = f"postgresql+pg8000://{DB_USER}:{DB_PASS}@/{DB_NAME}?unix_sock=/cloudsql/{INSTANCE_CONNECTION_NAME}/.s.PGSQL.5432"
else:
    # Local fallback
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DATABASE_URL = f"postgresql+pg8000://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Models
class Department(Base):
    __tablename__ = "hr_departments"
    department_id = Column(Integer, primary_key=True, index=True)
    department_name = Column(String)
    parent_department_id = Column(Integer, nullable=True)
    region = Column(String)


class Employee(Base):
    __tablename__ = "hr_employees"
    emp_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    department_id = Column(Integer, ForeignKey("hr_departments.department_id"))
    job_title = Column(String)
    salary = Column(Float)
    status = Column(String)
    region = Column(String)
    level_name = Column(String)


app = FastAPI(title="Hacienda Bridge API")


@app.get("/hr/employees")
def get_employees(
    department_id: Optional[int] = None,
    region: Optional[str] = None,
    level: Optional[str] = None,
):
    db = SessionLocal()
    try:
        query = db.query(Employee)
        if department_id:
            query = query.filter(Employee.department_id == department_id)
        if region:
            query = query.filter(Employee.region == region)
        if level:
            query = query.filter(Employee.level_name == level)

        results = query.all()
        return {
            "items": [
                {
                    "emp_id": e.emp_id,
                    "full_name": e.full_name,
                    "department_id": e.department_id,
                    "job_title": e.job_title,
                    "salary": e.salary,
                    "status": e.status,
                    "region": e.region,
                    "level": e.level_name,
                }
                for e in results
            ],
            "count": len(results),
            "endpoint": "/hr/employees",
        }
    finally:
        db.close()


@app.get("/hr/departments")
def get_departments(region: Optional[str] = None):
    db = SessionLocal()
    try:
        query = db.query(Department)
        if region:
            query = query.filter(Department.region == region)

        results = query.all()
        return {
            "items": [
                {
                    "department_id": d.department_id,
                    "department_name": d.department_name,
                    "parent_department_id": d.parent_department_id,
                    "region": d.region,
                }
                for d in results
            ],
            "count": len(results),
            "endpoint": "/hr/departments",
        }
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}
