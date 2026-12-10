import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.database import SessionLocal
from app.models.users_models import Users
from app.auth.jwt import hash_passsword

client = TestClient(app)


@pytest.fixture
def db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def user(db):
    hashed = hash_passsword("12345678")


    new_user = Users(name="test",
                     email="test@gmail.com",
                     password_hash=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    try:
        yield new_user
    finally:
        db.delete(new_user)
        db.commit()


def test_user_register(db):

    try:    
        response = client.post("/auth/register",
                               json={"email" : "test@gmail.com",
                                     "name" : "test",
                                     "password" : "12345678",
                                     "password_confirm" : "12345678"})

        assert response.status_code == 200
    finally:

        search = db.query(Users).filter(Users.email == "test@gmail.com").first()

        if search:
            db.delete(search)
            db.commit()

def test_user_login(user):
    response = client.post("/auth/login",
                           json={"email" : user.email,
                                 "password" : "12345678"})

    assert response.status_code == 200

