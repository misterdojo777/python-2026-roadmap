"""
Teams Router
===========

Endpoints for team management.

Key concepts:
- Team creation and membership
- Many-to-many relationships
- Team-based permissions
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.team import Team, TeamMember
from app.models.user import User
from app.schemas.team import Team as TeamSchema
from app.schemas.team import TeamCreate, TeamMemberAdd, TeamUpdate

router = APIRouter(prefix="/teams", tags=["Teams"])


@router.post("", response_model=TeamSchema, status_code=status.HTTP_201_CREATED)
async def create_team(
    team_data: TeamCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Team:
    """
    Create a new team.

    Current user becomes the team owner.

    Example:
        POST /teams
        {
            "name": "Backend Team",
            "description": "API development team"
        }
    """
    new_team = Team(
        **team_data.model_dump(),
        owner_id=current_user.id,
    )

    db.add(new_team)
    await db.commit()
    await db.refresh(new_team)

    # Automatically add owner as a member
    member = TeamMember(
        team_id=new_team.id,
        user_id=current_user.id,
        role="owner",
    )
    db.add(member)
    await db.commit()

    return new_team


@router.get("", response_model=list[TeamSchema])
async def list_teams(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
) -> list[Team]:
    """
    List teams where user is a member or owner.

    Example:
        GET /teams
    """
    # Get teams where user is a member
    result = await db.execute(
        select(Team)
        .join(TeamMember)
        .where(TeamMember.user_id == current_user.id)
        .offset(skip)
        .limit(limit)
    )
    teams = result.scalars().all()

    return list(teams)


@router.get("/{team_id}", response_model=TeamSchema)
async def get_team(
    team_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Team:
    """
    Get team by ID.

    Users can only view teams they're members of.

    Example:
        GET /teams/123
    """
    result = await db.execute(select(Team).where(Team.id == team_id))
    team = result.scalar_one_or_none()

    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    # Check if user is a member
    member_result = await db.execute(
        select(TeamMember).where(
            (TeamMember.team_id == team_id)
            & (TeamMember.user_id == current_user.id)
        )
    )
    is_member = member_result.scalar_one_or_none() is not None

    if not is_member and team.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this team",
        )

    return team


@router.put("/{team_id}", response_model=TeamSchema)
async def update_team(
    team_id: int,
    team_update: TeamUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Team:
    """
    Update team (owner only).

    Example:
        PUT /teams/123
        {
            "name": "Updated Team Name",
            "description": "New description"
        }
    """
    result = await db.execute(select(Team).where(Team.id == team_id))
    team = result.scalar_one_or_none()

    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    # Only owner can update
    if team.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only team owner can update team",
        )

    # Update fields
    update_data = team_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(team, field, value)

    await db.commit()
    await db.refresh(team)

    return team


@router.delete("/{team_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_team(
    team_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> None:
    """
    Delete team (owner only).

    Example:
        DELETE /teams/123
    """
    result = await db.execute(select(Team).where(Team.id == team_id))
    team = result.scalar_one_or_none()

    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    if team.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only team owner can delete team",
        )

    await db.delete(team)
    await db.commit()


@router.post("/{team_id}/members", status_code=status.HTTP_201_CREATED)
async def add_team_member(
    team_id: int,
    member_data: TeamMemberAdd,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    """
    Add member to team (owner only).

    Example:
        POST /teams/123/members
        {
            "user_id": 456,
            "role": "member"
        }
    """
    # Verify team exists and user is owner
    result = await db.execute(select(Team).where(Team.id == team_id))
    team = result.scalar_one_or_none()

    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    if team.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only team owner can add members",
        )

    # Verify user exists
    user_result = await db.execute(
        select(User).where(User.id == member_data.user_id)
    )
    user = user_result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Check if already a member
    existing_result = await db.execute(
        select(TeamMember).where(
            (TeamMember.team_id == team_id)
            & (TeamMember.user_id == member_data.user_id)
        )
    )
    if existing_result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User is already a member",
        )

    # Add member
    new_member = TeamMember(
        team_id=team_id,
        user_id=member_data.user_id,
        role=member_data.role,
    )

    db.add(new_member)
    await db.commit()

    return {"message": f"User {user.username} added to team"}


@router.delete("/{team_id}/members/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_team_member(
    team_id: int,
    user_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> None:
    """
    Remove member from team (owner only).

    Example:
        DELETE /teams/123/members/456
    """
    # Verify team exists and user is owner
    result = await db.execute(select(Team).where(Team.id == team_id))
    team = result.scalar_one_or_none()

    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    if team.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only team owner can remove members",
        )

    # Find membership
    member_result = await db.execute(
        select(TeamMember).where(
            (TeamMember.team_id == team_id) & (TeamMember.user_id == user_id)
        )
    )
    member = member_result.scalar_one_or_none()

    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User is not a member of this team",
        )

    # Prevent owner from removing themselves
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Team owner cannot remove themselves",
        )

    await db.delete(member)
    await db.commit()
