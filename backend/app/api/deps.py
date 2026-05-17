from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_token
from app.db.session import get_db

bearer = HTTPBearer()


def require_user(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> str:
    subject = decode_token(credentials.credentials)
    if not subject:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return subject


def db_session(db: Session = Depends(get_db)) -> Session:
    return db
