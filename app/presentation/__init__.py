# Incluir os routers da camada de apresentação aqui para facilitar a importação em main.py
from app.presentation.users.api.routers.users_routers import router as users_router
from app.presentation.veiculos.api.routes.veiculos_routes import router as veiculos_router

__all__ = ["users_router", "veiculos_router"]
