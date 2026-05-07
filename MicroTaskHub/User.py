# pip install fastapi uvicorn sqlalchemy psycopg2 pydantic
#  uvicorn User:app --reload

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# ================= DATABASE =================
DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/MicroTaskHubDB"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ================= MODEL =================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    fullname = Column(String)
    mobile = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

# Create table automatically
Base.metadata.create_all(bind=engine)

# ================= FASTAPI =================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================= REQUEST MODELS =================
class Signup(BaseModel):
    fullname: str
    mobile: str
    email: str
    password: str

class Signin(BaseModel):
    email: str
    password: str

# ================= ROUTES =================


# 🔹 Get all users
@app.get("/users")
def get_users():
    db = SessionLocal()
    try:
        users = db.query(User).all()

        # 👉 If DB is empty, return default users
        if not users:
            return [
                {
                    "id": 1,
                    "fullname": "Faiza",
                    "mobile": "9876543210",
                    "email": "faiza@gmail.com"
                },
                {
                    "id": 2,
                    "fullname": "Farhan",
                    "mobile": "9123456780",
                    "email": "farhan@gmail.com"
                }
            ]

        # 👉 If DB has data, return real users
        return [
            {
                "id": u.id,
                "fullname": u.fullname,
                "mobile": u.mobile,
                "email": u.email
            }
            for u in users
        ]

    finally:
        db.close()
# 🔹 Register
@app.post("/signup")
def signup(data: Signup):
    db = SessionLocal()

    # Check existing email
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        db.close()
        raise HTTPException(status_code=400, detail="Email already exists")

    user = User(
        fullname=data.fullname,
        mobile=data.mobile,
        email=data.email,
        password=data.password
    )

    db.add(user)
    db.commit()
    db.close()

    return {"message": "User registered successfully"}

# 🔹 Login
@app.post("/signin")
def signin(data: Signin):
    db = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email,
        User.password == data.password
    ).first()

    db.close()

    if user:
        return {"message": "Login successful"}
    else:
        return {"message": "Invalid email or password"}