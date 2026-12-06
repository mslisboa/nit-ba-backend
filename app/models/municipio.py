"""Modelo ORM da entidade ``municipio``.

Conforme ``docs/data-model.md`` §4.6.

``id_territorio_identidade`` pode permanecer nulo durante a preparação e
validação inicial dos dados, devendo ser NOT NULL após a validação da
base territorial.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CHAR, BigInteger, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao_municipio import InstituicaoMunicipio
    from app.models.territorio_identidade import TerritorioIdentidade


class Municipio(Base):
    """Município da Bahia e seu respectivo Território de Identidade."""

    __tablename__ = "municipio"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    codigo_ibge: Mapped[str] = mapped_column(CHAR(7), nullable=False, unique=True)
    nome: Mapped[str] = mapped_column(String(150), nullable=False)
    id_territorio_identidade: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("territorio_identidade.id", ondelete="SET NULL"),
        nullable=True,
    )

    territorio_identidade: Mapped[TerritorioIdentidade | None] = relationship(
        back_populates="municipios", foreign_keys=[id_territorio_identidade]
    )
    instituicoes: Mapped[list[InstituicaoMunicipio]] = relationship(
        back_populates="municipio", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<Municipio id={self.id} codigo_ibge={self.codigo_ibge!r}>"
