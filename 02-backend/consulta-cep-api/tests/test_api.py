import sys
from pathlib import Path

from fastapi.testclient import TestClient


CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = CURRENT_DIR.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app.dependencies import get_viacep_service
from app.exceptions import CepNotFoundError, UpstreamServiceError
from app.main import app
from app.schemas import AddressResponse


client = TestClient(app)


def test_healthcheck_returns_ok():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_get_address_by_cep_returns_400_for_invalid_cep():
    response = client.get("/api/v1/ceps/abc")

    assert response.status_code == 400
    assert response.json()["detail"] == "CEP invalido. Use exatamente 8 digitos."


def test_get_address_by_cep_returns_address():
    class FakeViaCepService:
        async def get_address(self, _: str) -> AddressResponse:
            return AddressResponse(
                cep="01001-000",
                logradouro="Praca da Se",
                bairro="Se",
                localidade="Sao Paulo",
                uf="SP",
            )

    app.dependency_overrides[get_viacep_service] = lambda: FakeViaCepService()

    response = client.get("/api/v1/ceps/01001000")

    assert response.status_code == 200
    assert response.json()["cep"] == "01001-000"
    app.dependency_overrides.clear()


def test_get_address_by_cep_returns_404():
    class FakeViaCepService:
        async def get_address(self, _: str):
            raise CepNotFoundError("CEP nao encontrado.")

    app.dependency_overrides[get_viacep_service] = lambda: FakeViaCepService()

    response = client.get("/api/v1/ceps/99999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "CEP nao encontrado."
    app.dependency_overrides.clear()


def test_get_address_by_cep_returns_502():
    class FakeViaCepService:
        async def get_address(self, _: str):
            raise UpstreamServiceError("Servico de CEP indisponivel no momento.")

    app.dependency_overrides[get_viacep_service] = lambda: FakeViaCepService()

    response = client.get("/api/v1/ceps/01001000")

    assert response.status_code == 502
    assert response.json()["detail"] == "Servico de CEP indisponivel no momento."
    app.dependency_overrides.clear()
