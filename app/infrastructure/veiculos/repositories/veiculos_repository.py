from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository
from app.domain.veiculos.value_objects.placa import Placa
from app.infrastructure.veiculos.db.models.veiculo_model import VeiculoModel
from app.infrastructure.veiculos.mappers.veiculo_entity_model import to_entity, to_model


class SqlAlchemyVeiculoRepository(VeiculoRepository):
    def __init__(self, session: Session):
        self.session: Session = session

    def create(self, veiculo: VeiculoEntity) -> VeiculoEntity:
        veiculo_model = to_model(veiculo)
        
        self.session.add(veiculo_model)
        self.session.commit()
        self.session.refresh(veiculo_model)
        
        return to_entity(veiculo_model)

    def read_all(self) -> list[VeiculoEntity]:
        stmt = select(VeiculoModel)
        
        result = self.session.execute(stmt).scalars().all()
        
        return [to_entity(row) for row in result]

    def read_by_id(self, veiculo_id: str) -> VeiculoEntity | None:
        stmt = select(VeiculoModel).where(VeiculoModel.id == veiculo_id)
        
        result = self.session.execute(stmt).scalar()
        
        return to_entity(result)

    def read_by_placa(self, placa: Placa) -> VeiculoEntity | None:
        stmt = select(VeiculoModel).where(VeiculoModel.placa == str(placa))
        
        result = self.session.execute(stmt).scalar()
        
        return to_entity(result)

    def read_by_user_id(self, user_id: str) -> list[VeiculoEntity]:
        stmt = select(VeiculoModel).where(VeiculoModel.user_id == user_id)
        
        result = self.session.execute(stmt).scalars().all()
        
        return [to_entity(row) for row in result]

    def update(self, veiculo: VeiculoEntity) -> VeiculoEntity:
        stmt = select(VeiculoModel).where(VeiculoModel.id == veiculo.id)
        model = self.session.execute(stmt).scalar()
        
        if not model:
            raise ValueError(f"Veículo com ID {veiculo.id} não encontrado")
        
        model.marca = veiculo.marca
        model.modelo = veiculo.modelo
        model.ano = veiculo.ano
        model.cor = veiculo.cor
        model.is_active = veiculo.is_active
        
        self.session.commit()
        self.session.refresh(model)
        return to_entity(model)

    def delete(self, veiculo_id: str) -> None:
        stmt = select(VeiculoModel).where(VeiculoModel.id == veiculo_id)
        
        result = self.session.execute(stmt).scalar()
        
        if result:
            self.session.delete(result)
            self.session.commit()