from app.core.settings import Settings, get_settings
from app.services.viacep import ViaCepService


def get_viacep_service() -> ViaCepService:
    settings: Settings = get_settings()
    return ViaCepService(
        base_url=settings.viacep_base_url,
        timeout=settings.http_timeout
    )

