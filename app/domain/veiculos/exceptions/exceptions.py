class VeiculoAlreadyExistsError(Exception):
    message = "Vehicle with this plate already exists."


class VeiculoNotFoundError(Exception):
    message = "Vehicle not found."


class InvalidPlacaError(Exception):
    message = "Invalid plate format."


class VeiculoUpdateError(Exception):
    message = "Error updating vehicle."