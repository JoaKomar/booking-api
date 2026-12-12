from jose import JWTError, jwt
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends, HTTPException
from app.database.database import get_db, Session
from datetime import datetime, timedelta
from app.models.users_models import Users
from app.config.config import ALGORITHM, SECRET_KEY_TOKEN
import bcrypt


bearer_scheme = HTTPBearer()

def create_token(user: Users):
    expire = datetime.now() +  timedelta(days=3)

    try:
        payload = {"sub" : str(user.id),
                   "exp" : expire}

        token = jwt.encode(payload,
                           SECRET_KEY_TOKEN,
                           algorithm=ALGORITHM)

        return token
    
    except:
        raise HTTPException(status_code=401,
                      detail="Invalid authorization",
                      headers={"WWW-Authenticate" : "Bearer"})


def verify_token(token):
    try:
        payload = jwt.decode(token,
                             SECRET_KEY_TOKEN, 
                             algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authorization")



def hash_passsword(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12)).decode()

def verify_password(password: str, hash_password: str):
    return bcrypt.checkpw(password.encode(), hash_password.encode())


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
                     db: Session = Depends(get_db)):

    payload = verify_token(credentials.credentials)

    user_id = int(payload["sub"])

    user = db.query(Users).filter(Users.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=401,
        detail="Invalid Authorization")

    if user.deleted == True:
        raise HTTPException(status_code=403,
        detail="Unauthorized")

    return user


def get_current_admin(admin: Users = Depends(get_current_user)):
    if admin.role != "admin":
        raise HTTPException(status_code=403,
                            detail="Unauthorized")
    return admin