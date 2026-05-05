from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class AddressResponse(BaseModel):
    cep: str
    logradouro: str
    bairro: str
    localidade: str
    uf: str
