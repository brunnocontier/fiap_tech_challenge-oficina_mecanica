from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.servicos.entities.servicos_entity import ServicoEntity
from app.domain.servicos.repositories.servicos_repository import ServicoRepository
from app.infrastructure.servicos.db.models.servico_model import ServicoModel
from app.infrastructure.servicos.mappers.servico_entity_model import to_entity, to_model


class SqlAlchemyServicoRepository(ServicoRepository):
	def __init__(self, session: Session):
		self.session: Session = session

	def create(self, servico: ServicoEntity) -> ServicoEntity:
		servico_model = to_model(servico)
		self.session.add(servico_model)
		self.session.commit()
		self.session.refresh(servico_model)
		return to_entity(servico_model)

	def read_all(self) -> list[ServicoEntity]:
		stmt = select(ServicoModel)
		result = self.session.execute(stmt).scalars().all()
		return [to_entity(row) for row in result]

	def read_by_id(self, servico_id: str) -> ServicoEntity | None:
		stmt = select(ServicoModel).where(ServicoModel.id == servico_id)
		result = self.session.execute(stmt).scalar()
		return to_entity(result)

	def update(self, servico: ServicoEntity) -> ServicoEntity:
		stmt = select(ServicoModel).where(ServicoModel.id == str(servico.id))
		model = self.session.execute(stmt).scalar()
		if not model:
			raise ValueError(f"Serviço com ID {servico.id} não encontrado")
		model.nome_servico = servico.nome_servico
		model.descricao_servico = servico.descricao_servico
		model.preco_servico = servico.preco_servico
		model.prazo_servico = servico.prazo_servico
		model.user_id = servico.user_id
		model.is_active = servico.is_active
		self.session.commit()
		self.session.refresh(model)
		return to_entity(model)

	def delete(self, servico_id: str) -> None:
		stmt = select(ServicoModel).where(ServicoModel.id == servico_id)
		result = self.session.execute(stmt).scalar()
		if result:
			self.session.delete(result)
			self.session.commit()
