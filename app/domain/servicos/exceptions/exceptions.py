class ServicoAlreadyExistsError(Exception):
    message = "Service with this code already exists."

class UserNotFoundError(Exception):
    message = "User with provided CPF/CNPJ not found."

class ServicoNotFoundError(Exception):
    message = "Service not found."        