from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.post import Post
from app.models.schemas import PaginatedPostsResponse, PostCreate
from app.models.user import User


def create_post(db: Session, payload: PostCreate) -> Post:
    user = db.get(User, payload.user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="user not found",
        )

    post = Post(user_id=payload.user_id, content=payload.content)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def get_all_posts(db: Session, page: int, limit: int) -> PaginatedPostsResponse:
    offset = (page - 1) * limit
    total = db.scalar(select(func.count()).select_from(Post)) or 0
    posts = db.scalars(
        select(Post).order_by(Post.created_at.desc()).offset(offset).limit(limit)
    ).all()
    return PaginatedPostsResponse(page=page, limit=limit, total=total, items=posts)


def get_posts_by_user(db: Session, user_id: int, page: int, limit: int) -> PaginatedPostsResponse:
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="user not found",
        )

    offset = (page - 1) * limit
    total = db.scalar(select(func.count()).select_from(Post).where(Post.user_id == user_id)) or 0
    posts = db.scalars(
        select(Post)
        .where(Post.user_id == user_id)
        .order_by(Post.created_at.desc())
        .offset(offset)
        .limit(limit)
    ).all()
    return PaginatedPostsResponse(page=page, limit=limit, total=total, items=posts)
