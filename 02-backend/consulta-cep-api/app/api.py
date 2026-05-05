from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_viacep_service
from app.exceptions import CepNotFoundError, InvalidCepError, UpstreamServiceError
from app.schemas import AddressResponse, HealthResponse
from app.services.viacep import ViaCepService


router = APIRouter(prefix="/api/v1", tags=["consulta-cep"])


@router.get("/health", response_model=HealthResponse)
async def healthcheck() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/ceps/{cep}", response_model=AddressResponse)
async def get_address_by_cep(
    cep: str,
    service: ViaCepService = Depends(get_viacep_service),
) -> AddressResponse:
    try:
        return await service.get_address(cep)
    except InvalidCepError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except CepNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except UpstreamServiceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
