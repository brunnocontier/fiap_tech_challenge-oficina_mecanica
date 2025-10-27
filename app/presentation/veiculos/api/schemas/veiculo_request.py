from typing import Optional

from pydantic import BaseModel, field_validator

from app.application.veiculos.dtos import VeiculoCreateInput, VeiculoUpdateInput


class VeiculoCreateSchema(BaseModel):
    placa: str
    marca: str
    modelo: str
    ano: int
    cor: str
    cpf_cnpj_cliente: Optional[str] = None

    @field_validator("placa")
    @classmethod
    def validate_placa(cls, v: str) -> str:
        if not v or len(v.strip()) == 0:
            raise ValueError("Placa não pode ser vazia")
        return v.strip().upper()

    @field_validator("marca", "modelo", "cor")
    @classmethod
    def validate_not_empty(cls, v: str) -> str:
        if not v or len(v.strip()) == 0:
            raise ValueError("Campo não pode ser vazio")
        return v.strip()

    @field_validator("ano")
    @classmethod
    def validate_ano(cls, v: int) -> int:
        if v < 1900 or v > 2100:
            raise ValueError("Ano deve estar entre 1900 e 2100")
        return v
    
    @field_validator("cpf_cnpj_cliente")
    @classmethod
    def validate_cpf_cnpj(cls, v: Optional[str]) -> Optional[str]:
        """Valida formato do CPF/CNPJ se fornecido"""
        if v is not None and len(v.strip()) == 0:
            raise ValueError("CPF/CNPJ não pode ser vazio")
        return v.strip() if v else None

    def to_dto(self) -> VeiculoCreateInput:
        return VeiculoCreateInput(
            placa=self.placa,
            marca=self.marca,
            modelo=self.modelo,
            ano=self.ano,
            cor=self.cor,
            user_id=self.user_id,
        )


class VeiculoUpdateSchema(BaseModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    ano: Optional[int] = None
    cor: Optional[str] = None

    @field_validator("marca", "modelo", "cor")
    @classmethod
    def validate_not_empty(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and len(v.strip()) == 0:
            raise ValueError("Campo não pode ser vazio")
        return v.strip() if v else None

    @field_validator("ano")
    @classmethod
    def validate_ano(cls, v: Optional[int]) -> Optional[int]:
        if v is not None and (v < 1900 or v > 2100):
            raise ValueError("Ano deve estar entre 1900 e 2100")
        return v

    def to_dto(self) -> VeiculoUpdateInput:
        return VeiculoUpdateInput(
            marca=self.marca,
            modelo=self.modelo,
            ano=self.ano,
            cor=self.cor,
        )