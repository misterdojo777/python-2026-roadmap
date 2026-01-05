"""
Team Models
===========

SQLAlchemy models for teams and team memberships.

Key concepts:
- Many-to-many relationships via association table
- Composite unique constraints
- Team ownership and members
"""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Team(Base):
    """Team model for organizing users and tasks."""

    __tablename__ = "teams"

    # Primary key
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # Team fields
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text)

    # Foreign keys
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # Relationships
    owner: Mapped["User"] = relationship()  # noqa: F821
    members: Mapped[list["TeamMember"]] = relationship(
        back_populates="team",
        cascade="all, delete-orphan",
    )
    tasks: Mapped[list["Task"]] = relationship(  # noqa: F821
        back_populates="team",
    )

    def __repr__(self) -> str:
        """String representation for debugging."""
        return f"<Team(id={self.id}, name='{self.name}')>"


class TeamMember(Base):
    """
    Association table for team memberships.

    This is a many-to-many relationship between users and teams,
    with additional metadata (role, joined_at).
    """

    __tablename__ = "team_members"

    # Composite primary key
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # Foreign keys
    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.id", ondelete="CASCADE"),
        nullable=False,
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    # Membership metadata
    role: Mapped[str] = mapped_column(String(50), default="member", nullable=False)
    joined_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    team: Mapped["Team"] = relationship(back_populates="members")
    user: Mapped["User"] = relationship(  # noqa: F821
        back_populates="team_memberships",
    )

    # Ensure a user can't join the same team twice
    __table_args__ = (
        UniqueConstraint("team_id", "user_id", name="uq_team_user"),
    )

    def __repr__(self) -> str:
        """String representation for debugging."""
        return f"<TeamMember(team_id={self.team_id}, user_id={self.user_id})>"
