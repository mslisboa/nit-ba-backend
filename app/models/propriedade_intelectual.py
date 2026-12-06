"""Modelo ORM da entidade ``propriedade_intelectual``.

Conforme ``docs/data-model.md`` §4.4.

Não armazena ``id_nit`` diretamente; a relação com o NIT é representada
em ``nit_propriedade_intelectual``.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, Date, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao import Instituicao  # noqa: F401
    from app.models.instituicao_municipio import InstituicaoMunicipio  # noqa: F401
    from app.models.nit import Nit  # noqa: F401
    from app.models.nit_propriedade_intelectual import NitPropriedadeIntelectual  # noqa: F401
    from app.models.pi_instituicao import PiInstituicao  # noqa: F401
    from app.models.pi_pesquisador import PiPesquisador  # noqa: F401


class PropriedadeIntelectual(Base):
    """Propriedade intelectual importada da BADEPI."""

    __tablename__ = "propriedade_intelectual"
    __table_args__ = (
        UniqueConstraint(
            "identificador_badepi",
            name="uq_propriedade_intelectual_identificador_badepi",
        ),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    identificador_badepi: Mapped[str] = mapped_column(String(100), nullable=False)
    titulo: Mapped[str | None] = mapped_column(Text, nullable=True)
    tipo_pi: Mapped[str] = mapped_column(String(60), nullable=False)
    numero_processo: Mapped[str | None] = mapped_column(String(80), nullable=True)
    data_deposito: Mapped[date | None] = mapped_column(Date, nullable=True)
    data_publicacao: Mapped[date | None] = mapped_column(Date, nullable=True)
    situacao: Mapped[str | None] = mapped_column(String(100), nullable=True)
    data_atualizacao_fonte: Mapped[date | None] = mapped_column(Date, nullable=True)

    pesquisadores: Mapped[list[PiPesquisador]] = relationship(
        back_populates="propriedade_intelectual", cascade="all, delete-orphan"
    )
    instituicoes: Mapped[list[PiInstituicao]] = relationship(
        back_populates="propriedade_intelectual", cascade="all, delete-orphan"
    )
    nits: Mapped[list[NitPropriedadeIntelectual]] = relationship(
        back_populates="propriedade_intelectual", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return (
            f"<PropriedadeIntelectual id={self.id} "
            f"identificador_badepi={self.identificador_badepi!r}>"
        )
