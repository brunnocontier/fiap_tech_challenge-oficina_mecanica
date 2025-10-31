# Incluir os routers da camada de apresentação aqui para facilitar a importação em main.py
from app.presentation.users.api.routers.users_routers import router as users_router
from app.presentation.veiculos.api.routes.veiculos_routes import router as veiculos_router
from app.presentation.estoque.api.routes.estoque_routes import router as estoque_router
from app.presentation.servicos.api.routes.servicos_routes import router as servicos_router
from app.presentation.ordens_servico.ordem_servico_controller import router as ordens_servico_router

__all__ = ["users_router", "veiculos_router", "estoque_router", "servicos_router", "ordens_servico_router"]
