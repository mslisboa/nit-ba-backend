"""Modelo ORM da entidade ``instituicao``.

Conforme ``docs/data-model.md`` §4.1.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao_municipio import InstituicaoMunicipio
    from app.models.nit import Nit
    from app.models.pesquisador_instituicao import PesquisadorInstituicao
    from app.models.pi_instituicao import PiInstituicao


class Instituicao(Base):
    """Instituição de ciência, tecnologia e inovação.

    Pode existir sem NIT cadastrado. A presença em municípios é
    representada em ``instituicao_municipio``.
    """

    __tablename__ = "instituicao"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(250), nullable=False)
    sigla: Mapped[str | None] = mapped_column(String(50), nullable=True)
    tipo: Mapped[str | None] = mapped_column(String(80), nullable=True)
    natureza: Mapped[str | None] = mapped_column(String(40), nullable=True)
    site: Mapped[str | None] = mapped_column(Text, nullable=True)

    nit: Mapped[Nit | None] = relationship(
        back_populates="instituicao", uselist=False, cascade="all, delete-orphan"
    )
    pesquisadores: Mapped[list[PesquisadorInstituicao]] = relationship(
        back_populates="instituicao", cascade="all, delete-orphan"
    )
    propriedade_intelectual: Mapped[list[PiInstituicao]] = relationship(
        back_populates="instituicao", cascade="all, delete-orphan"
    )
    municipios: Mapped[list[InstituicaoMunicipio]] = relationship(
        back_populates="instituicao", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<Instituicao id={self.id} nome={self.nome!r}>"
