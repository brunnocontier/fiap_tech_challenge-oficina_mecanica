class OrdemServicoException(Exception):
    """Exceção base para ordens de serviço"""
    pass


class OrdemServicoNotFoundError(OrdemServicoException):
    """Ordem de serviço não encontrada"""
    pass


class OrdemServicoAlreadyExistsError(OrdemServicoException):
    """Ordem de serviço já existe"""
    pass


class EstoqueInsuficienteError(OrdemServicoException):
    """Estoque insuficiente para a ordem de serviço"""
    pass


class StatusInvalidoError(OrdemServicoException):
    """Status inválido para a operação"""
    pass


class ClienteNotFoundError(OrdemServicoException):
    """Cliente não encontrado"""
    pass


class ServicoNotFoundError(OrdemServicoException):
    """Serviço não encontrado"""
    pass


class VeiculoNotFoundError(OrdemServicoException):
    """Veículo não encontrado"""
    pass


class OrdemServicoValidationError(OrdemServicoException):
    """Erro de validação da ordem de serviço"""
    pass