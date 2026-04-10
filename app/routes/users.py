from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from app.controllers.user_controller import create_user, get_user_by_id
from app.database.connection import get_db
from app.models.schemas import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user_route(payload: UserCreate, db: Session = Depends(get_db)) -> UserResponse:
    return create_user(db, payload)


@router.get("/{user_id}", response_model=UserResponse)
def get_user_route(
    user_id: int = Path(..., gt=0), db: Session = Depends(get_db)
) -> UserResponse:
    return get_user_by_id(db, user_id)
