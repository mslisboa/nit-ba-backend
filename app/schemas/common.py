"""Schemas comuns: paginação, filtros base e envelopes de resposta.

Conforme ``docs/architecture.md`` §7.2 e §7.3.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator


class PaginationParams(BaseModel):
    """Parâmetros de paginação para listagens."""

    page: int = Field(default=1, ge=1, description="Número da página (começa em 1).")
    page_size: int = Field(
        default=20, ge=1, le=100, description="Itens por página (máx. 100)."
    )

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.page_size

    @property
    def limit(self) -> int:
        return self.page_size


class PageResponse(BaseModel):
    """Envelope de resposta paginada."""

    data: list
    pagination: dict


class BaseFilter(BaseModel):
    """Filtro base com busca textual opcional."""

    q: str | None = Field(
        default=None,
        description="Busca textual (aplica-se aos campos de nome/título de cada entidade).",
    )

    @field_validator("q")
    @classmethod
    def _strip_q(cls, v: str | None) -> str | None:
        if v is not None:
            v = v.strip()
            return v or None
        return v
