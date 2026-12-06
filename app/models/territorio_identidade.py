"""Modelo ORM da entidade ``territorio_identidade``.

Conforme ``docs/data-model.md`` §4.5.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.municipio import Municipio


class TerritorioIdentidade(Base):
    """Território de Identidade da Bahia."""

    __tablename__ = "territorio_identidade"
    __table_args__ = (
        UniqueConstraint("codigo", name="uq_territorio_identidade_codigo"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(150), nullable=False)
    codigo: Mapped[str | None] = mapped_column(String(30), nullable=True)

    municipios: Mapped[list[Municipio]] = relationship(
        back_populates="territorio_identidade", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<TerritorioIdentidade id={self.id} nome={self.nome!r}>"
