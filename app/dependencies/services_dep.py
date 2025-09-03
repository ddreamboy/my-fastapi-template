from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.service import AuthService
from app.dependencies.dao_dep import (
    get_session_with_commit,
    get_session_without_commit,
)


async def get_auth_service_with_commit(
    session: AsyncSession = Depends(get_session_with_commit),
):
    return AuthService(session)


async def get_auth_service_without_commit(
    session: AsyncSession = Depends(get_session_without_commit),
):
    return AuthService(session)
