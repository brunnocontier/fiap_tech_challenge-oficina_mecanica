import uvicorn

from app.core.api.app_factory import create_app
from app.presentation import users_router, veiculos_router, estoque_router, servicos_router, ordens_servico_router

app = create_app()


@app.get("/health", tags=["Root"])
async def read_health():
    return {"message": "Welcome to the Tech Challenge FIAP - Oficina Mecânica API!"}


app.include_router(router=users_router, prefix="/users", tags=["Users"])
app.include_router(router=veiculos_router, prefix="/veiculos", tags=["Veículos"])
app.include_router(router=estoque_router, prefix="/estoque", tags=["Estoque"])
app.include_router(router=servicos_router, prefix="/servicos", tags=["Serviços"])
app.include_router(router=ordens_servico_router, prefix="/ordens-servico", tags=["Ordens de Serviço"])


if __name__ == "__main__":
    config_server = uvicorn.Config(
        app=app,
        host="0.0.0.0",
        port=9999,
        workers=2,
    )

    server = uvicorn.Server(config_server)

    server.run()
