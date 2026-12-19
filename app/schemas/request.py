from typing import Optional
from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(..., description="The input prompt for text generation", min_length=1)
    model: Optional[str] = Field(default=None, description="Model identifier to use for generation")
    temperature: Optional[float] = Field(default=None, ge=0.0, le=2.0, description="Sampling temperature")
    max_tokens: Optional[int] = Field(default=None, gt=0, le=4096, description="Max tokens to generate")


class GenerateResponse(BaseModel):
    text: str = Field(..., description="Generated text response")
    model: str = Field(..., description="Model used for generation")
    prompt_tokens: int = Field(default=0, description="Number of tokens in prompt")
    completion_tokens: int = Field(default=0, description="Number of tokens in completion")


class HealthResponse(BaseModel):
    status: str = Field(default="ok", description="Service health status")
    app_name: str = Field(..., description="Application name")
    version: str = Field(default="0.1.0", description="Application version")
