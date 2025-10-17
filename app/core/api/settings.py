from pydantic import BaseModel

# Metadados/tags do OpenAPI
OPENAPI_TAGS = [
    {
        "name": "API - Tech Challenge FIAP - Oficina Mecânica",
        "description": "Desafio proposto pela FIAP para fazer a gestão de uma oficina mecânica.",
    }
]


class Settings(BaseModel):
    app_title: str = "Oficina Mecânica - Tech Challenge FIAP"
    app_description: str = "API desenvolvida para o Tech Challenge FIAP - Oficina Mecânica."
    app_version: str = "0.0.1"
    cors_origins: list[str] = ["*"]
    host: str = "0.0.0.0"
    port: int = 9999
    workers: int = 2


settings = Settings()
