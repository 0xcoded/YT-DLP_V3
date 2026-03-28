from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi import Depends, HTTPException
import jwt

# 🔐 Configuración
SECRET = "supersecretkey"
ALGORITHM = "HS256"

# OAuth2 → usa /login
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# 👤 Usuario mock (sin DB)
fake_users = {
    "admin": {"password": "1234"}
}


# 🔐 LOGIN
def login(form_data: OAuth2PasswordRequestForm):
    user = fake_users.get(form_data.username)

    if not user or user["password"] != form_data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = jwt.encode(
        {"sub": form_data.username},
        SECRET,
        algorithm=ALGORITHM
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# 🔒 VALIDACIÓN JWT (CORRECTO)
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return username

    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")