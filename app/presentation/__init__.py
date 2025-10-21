# Incluir os routers da camada de apresentação aqui para facilitar a importação em main.py
from app.presentation.users.api.routers.users_routers import router as users_router

__all__ = ["users_router"]
