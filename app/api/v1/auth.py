from loguru import logger
from fastapi import APIRouter, Depends, Response

from app.auth.models import User
from app.auth.schemas import SUserAuth, SUserInfo, SUserRegister
from app.auth.service import AuthService
from app.auth.utils import set_tokens
from app.dependencies.auth_dep import (
    check_refresh_token,
    get_current_user,
)
from app.dependencies.services_dep import (
    get_auth_service_with_commit,
    get_auth_service_without_commit,
)

router = APIRouter()


@router.post("/register/", status_code=201)
async def register_user(
    user_data: SUserRegister,
    auth_service: AuthService = Depends(get_auth_service_with_commit),
) -> dict:
    """Регистрация нового пользователя"""
    logger.debug(f"Registering user with data: {user_data}")
    try:
        await auth_service.register_user(user_data)
        logger.debug("User registered successfully")
        return {"message": "Вы успешно зарегистрированы!"}
    except Exception as e:
        logger.error(f"Registration failed with error: {e}")
        raise


@router.post("/login/")
async def login_user(
    response: Response,
    user_data: SUserAuth,
    auth_service: AuthService = Depends(get_auth_service_without_commit),
) -> dict:
    """Авторизация пользователя"""
    logger.debug(f"Login attempt for phone: {user_data.phone_number}")
    try:
        user = await auth_service.login_user(user_data)
        logger.debug(f"Login successful for user: {user.id}")
        set_tokens(response, user.id)
        return {"ok": True, "message": "Вы успешно авторизованы!"}
    except Exception as e:
        logger.error(f"Login failed with error: {e}")
        raise


@router.post("/logout/")
async def logout(response: Response):
    "Выход пользователя из системы"
    # TODO: Сделать инвалидацию JWT-токенов в Redis
    response.delete_cookie("user_access_token")
    response.delete_cookie("user_refresh_token")

    return {"message": "Пользователь успешно вышел из системы"}


@router.get("/me/", response_model=SUserInfo)
async def get_me(user_data: User = Depends(get_current_user)):
    """Возвращает информармацию о текущем пользователе"""
    return SUserInfo.model_validate(user_data)


@router.post("/refresh")
async def process_refresh_token(
    response: Response, user: User = Depends(check_refresh_token)
):
    """Обновляет JWT-токены с использованием refresh-токена"""
    set_tokens(response, user.id)
    return {"message": "Токены успешно обновлены"}


@router.get("/all_users/", response_model=list[SUserInfo])
async def get_all_users(
    auth_service: AuthService = Depends(get_auth_service_without_commit),
):
    """Возвращает информацию о всех пользователях"""
    users = await auth_service.get_all_users()
    return [SUserInfo.model_validate(user) for user in users]
