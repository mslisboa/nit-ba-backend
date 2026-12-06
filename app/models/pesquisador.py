"""Modelo ORM da entidade ``pesquisador``.

Conforme ``docs/data-model.md`` §4.3.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.pesquisador_instituicao import PesquisadorInstituicao
    from app.models.pi_pesquisador import PiPesquisador


class Pesquisador(Base):
    """Pesquisador identificado nas fontes do Observatório/SIMCC.

    Identificadores externos (``id_simcc``, ``id_lattes``, ``orcid``)
    devem ser únicos quando disponíveis.
    """

    __tablename__ = "pesquisador"
    __table_args__ = (
        UniqueConstraint("id_simcc", name="uq_pesquisador_id_simcc"),
        UniqueConstraint("id_lattes", name="uq_pesquisador_id_lattes"),
        UniqueConstraint("orcid", name="uq_pesquisador_orcid"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(250), nullable=False)
    id_simcc: Mapped[str | None] = mapped_column(String(100), nullable=True)
    id_lattes: Mapped[str | None] = mapped_column(String(50), nullable=True)
    orcid: Mapped[str | None] = mapped_column(String(30), nullable=True)

    instituicoes: Mapped[list[PesquisadorInstituicao]] = relationship(
        back_populates="pesquisador", cascade="all, delete-orphan"
    )
    propriedade_intelectual: Mapped[list[PiPesquisador]] = relationship(
        back_populates="pesquisador", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<Pesquisador id={self.id} nome={self.nome!r}>"
