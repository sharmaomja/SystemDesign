from fastapi import APIRouter, Depends, Path, Query, status
from sqlalchemy.orm import Session

from app.controllers.post_controller import create_post, get_all_posts, get_posts_by_user
from app.database.connection import get_db
from app.models.schemas import PaginatedPostsResponse, PostCreate, PostResponse

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post_route(payload: PostCreate, db: Session = Depends(get_db)) -> PostResponse:
    return create_post(db, payload)


@router.get("", response_model=PaginatedPostsResponse)
def get_all_posts_route(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
) -> PaginatedPostsResponse:
    return get_all_posts(db, page, limit)


@router.get("/user/{user_id}", response_model=PaginatedPostsResponse)
def get_posts_by_user_route(
    user_id: int = Path(..., gt=0),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
) -> PaginatedPostsResponse:
    return get_posts_by_user(db, user_id, page, limit)
