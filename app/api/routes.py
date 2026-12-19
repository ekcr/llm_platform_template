from fastapi import APIRouter, Depends
from app.core.config import settings
from app.schemas.request import GenerateRequest, GenerateResponse, HealthResponse
from app.services.llm_service import LLMService

router = APIRouter()


def get_llm_service() -> LLMService:
    return LLMService()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """Return application health status."""
    return HealthResponse(
        status="ok",
        app_name=settings.app_name,
        version="0.1.0",
    )


@router.post("/generate", response_model=GenerateResponse, tags=["LLM"])
async def generate_text(
    request: GenerateRequest,
    llm_service: LLMService = Depends(get_llm_service),
) -> GenerateResponse:
    """Generate text using the configured LLM service."""
    return await llm_service.generate(request)
