from fastapi import APIRouter, Depends, HTTPException
from app.auth.jwt import verify_password, hash_passsword, create_token, bcrypt
from app.models.users_models import Users

from app.database.database import get_db, Session
from app.schemas.users_schemas import UserLogin, UserRegister

router = APIRouter(prefix="/auth")


@router.post("/register")
def register_user(user: UserRegister,
                  db: Session = Depends(get_db)):

    if user.password != user.password_confirm:
        raise HTTPException(status_code=400,
                             detail="The passwords are not the same")

    password_bytes = user.password.encode("utf-8")

    if len(password_bytes) > 72:
        raise HTTPException(status_code=400, detail="The password is too long")

    hashed = hash_passsword(user.password)

    new_user = Users(name=user.name,
                     email=user.email,
                     password_hash=hashed)
    
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"detail" : "User created successfully"}

@router.post("/login")
def login_user(user: UserLogin,
               db: Session = Depends(get_db)):

    search = db.query(Users).filter(Users.email == user.email).first()

    if search is None:
        raise HTTPException(status_code=403, detail="Unauthorized")

    if not verify_password(user.password, search.password_hash):
        raise HTTPException(status_code=403,detail="Unauthorized")

    token = create_token(search)

    return {"access_token" : token,
            "token_type" : "Bearer"}




