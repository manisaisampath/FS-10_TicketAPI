from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Comment, Ticket, User
from app.schemas import CommentCreate, CommentResponse


router = APIRouter(prefix="/tickets/{ticket_id}/comments", tags=["comments"])


@router.post("", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(ticket_id: int, payload: CommentCreate, db: Session = Depends(get_db)):
    if db.get(Ticket, ticket_id) is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if db.get(User, payload.user_id) is None:
        raise HTTPException(status_code=422, detail="User not found")
    comment = Comment(ticket_id=ticket_id, user_id=payload.user_id, content=payload.content)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@router.get("", response_model=list[CommentResponse])
def list_comments(ticket_id: int, db: Session = Depends(get_db)):
    if db.get(Ticket, ticket_id) is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    statement = select(Comment).where(Comment.ticket_id == ticket_id).order_by(Comment.id)
    return db.scalars(statement).all()
