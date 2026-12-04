from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from app.models import TicketPriority, TicketStatus


Name = Annotated[str, Field(min_length=2, max_length=100)]
Title = Annotated[str, Field(min_length=3, max_length=150)]
CommentContent = Annotated[str, Field(min_length=1, max_length=2000)]


class UserCreate(BaseModel):
    name: Name
    email: EmailStr


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr


class TicketCreate(BaseModel):
    title: Title
    description: str
    priority: TicketPriority
    user_id: int


class TicketUpdate(BaseModel):
    title: Title | None = None
    description: str | None = None
    status: TicketStatus | None = None
    priority: TicketPriority | None = None

    @model_validator(mode="after")
    def require_at_least_one_field(self):
        if not any(value is not None for value in self.model_dump().values()):
            raise ValueError("At least one field must be provided")
        return self


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    status: TicketStatus
    priority: TicketPriority
    user_id: int


class CommentCreate(BaseModel):
    user_id: int
    content: CommentContent


class CommentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ticket_id: int
    user_id: int
    content: str
