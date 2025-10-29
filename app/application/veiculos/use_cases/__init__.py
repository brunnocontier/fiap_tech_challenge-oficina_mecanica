from app.application.veiculos.use_cases.veiculo_create import VeiculoCreateUseCase
from app.application.veiculos.use_cases.veiculo_delete import VeiculoDeleteUseCase
from app.application.veiculos.use_cases.veiculo_read_all import VeiculoReadAllUseCase
from app.application.veiculos.use_cases.veiculo_read_by_id import VeiculoReadByIdUseCase
from app.application.veiculos.use_cases.veiculo_read_by_placa import VeiculoReadByPlacaUseCase
from app.application.veiculos.use_cases.veiculo_read_by_proprietario import VeiculoReadByProprietarioUseCase
from app.application.veiculos.use_cases.veiculo_update import VeiculoUpdateUseCase

__all__ = [
    "VeiculoCreateUseCase",
    "VeiculoDeleteUseCase",
    "VeiculoReadAllUseCase",
    "VeiculoReadByIdUseCase",
    "VeiculoReadByPlacaUseCase",
    "VeiculoReadByProprietarioUseCase",
    "VeiculoUpdateUseCase",
]