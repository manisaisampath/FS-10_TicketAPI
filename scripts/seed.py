import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import Base, SessionLocal, engine
from app.models import Comment, Ticket, TicketPriority, TicketStatus, User


def seed() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(User).first():
            return

        users = [
            User(name="Example Alice", email="alice@example.com"),
            User(name="Example Bob", email="bob@example.com"),
        ]
        db.add_all(users)
        db.flush()

        tickets = [
            Ticket(
                title="Example login issue",
                description="Synthetic seed ticket for login troubleshooting.",
                status=TicketStatus.OPEN,
                priority=TicketPriority.HIGH,
                user_id=users[0].id,
            ),
            Ticket(
                title="Example billing question",
                description="Synthetic seed ticket for a billing question.",
                status=TicketStatus.IN_PROGRESS,
                priority=TicketPriority.MEDIUM,
                user_id=users[1].id,
            ),
        ]
        db.add_all(tickets)
        db.flush()

        db.add_all(
            [
                Comment(
                    ticket_id=tickets[0].id,
                    user_id=users[1].id,
                    content="Synthetic comment: investigating the issue.",
                ),
                Comment(
                    ticket_id=tickets[1].id,
                    user_id=users[0].id,
                    content="Synthetic comment: reviewing the account.",
                ),
            ]
        )
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed()
