import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

metadata = [
    {
        "name": "API - Tech Challenge FIAP - Oficina Mecânica",
        "description": "Desafio proposto pela FIAP para fazer a gestão de uma oficina mecânica.",
    }
]


app = FastAPI(
    title="Oficina Mecânica - Tech Challenge FIAP",
    description="API desenvolvida para o Tech Challenge FIAP - Oficina Mecânica.",
    version="0.0.1",
    openapi_tags=metadata,
)

ORIGINS = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to the Tech Challenge FIAP - Oficina Mecânica API!"}


if __name__ == "__main__":
    config_server = uvicorn.Config(
        app=app,
        host="0.0.0.0",
        port=9999,
        workers=2,
    )

    server = uvicorn.Server(config_server)

    server.run()
