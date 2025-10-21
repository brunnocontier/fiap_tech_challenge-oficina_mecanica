class UserAlreadyExistsError(Exception):
    message = "User with this email already exists."


class InvalidCredentialsError(Exception):
    message = "Invalid email or password."


class UserNotFoundError(Exception):
    message = "User not found."


class UnauthorizedError(Exception):
    message = "Unauthorized access."


class InvalidCpfCnpjError(Exception):
    message = "Invalid CPF/CNPJ value."
