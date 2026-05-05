import re

import httpx

from app.exceptions import CepNotFoundError, InvalidCepError, UpstreamServiceError
from app.schemas import AddressResponse


CEP_PATTERN = re.compile(r"^\d{8}$")


class ViaCepService:
    def __init__(self, base_url: str, timeout: float) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _validate_cep(self, cep: str) -> str:
        normalized_cep = cep.strip()

        if not CEP_PATTERN.fullmatch(normalized_cep):
            raise InvalidCepError("CEP invalido. Use exatamente 8 digitos.")

        return normalized_cep

    async def get_address(self, cep: str) -> AddressResponse:
        normalized_cep = self._validate_cep(cep)
        url = f"{self.base_url}/{normalized_cep}/json/"

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise UpstreamServiceError("Falha ao consultar o servico de CEP.") from exc
        except httpx.HTTPError as exc:
            raise UpstreamServiceError("Servico de CEP indisponivel no momento.") from exc

        data = response.json()
        if data.get("erro") is True:
            raise CepNotFoundError("CEP nao encontrado.")

        return AddressResponse(
            cep=data["cep"],
            logradouro=data.get("logradouro", ""),
            bairro=data.get("bairro", ""),
            localidade=data.get("localidade", ""),
            uf=data.get("uf", ""),
        )
