"""Modelo ORM da entidade associativa ``pesquisador_instituicao``.

Conforme ``docs/data-model.md`` §5.1.

Chave primária composta permitindo um único vínculo por par
pesquisador/instituição (simplificação do MVP).
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Date,
    ForeignKey,
    PrimaryKeyConstraint,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao import Instituicao
    from app.models.pesquisador import Pesquisador


class PesquisadorInstituicao(Base):
    """Vínculo entre pesquisador e instituição (N:N)."""

    __tablename__ = "pesquisador_instituicao"
    __table_args__ = (
        PrimaryKeyConstraint(
            "id_pesquisador",
            "id_instituicao",
            name="pk_pesquisador_instituicao",
        ),
        CheckConstraint(
            "data_fim IS NULL OR data_inicio IS NULL OR data_fim >= data_inicio",
            name="ck_pesquisador_instituicao_data_valida",
        ),
    )

    id_pesquisador: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("pesquisador.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_instituicao: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("instituicao.id", ondelete="CASCADE"),
        nullable=False,
    )
    tipo_vinculo: Mapped[str | None] = mapped_column(String(80), nullable=True)
    data_inicio: Mapped[date | None] = mapped_column(Date, nullable=True)
    data_fim: Mapped[date | None] = mapped_column(Date, nullable=True)

    pesquisador: Mapped[Pesquisador] = relationship(
        back_populates="instituicoes", foreign_keys=[id_pesquisador]
    )
    instituicao: Mapped[Instituicao] = relationship(
        back_populates="pesquisadores", foreign_keys=[id_instituicao]
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return (
            f"<PesquisadorInstituicao pesquisador={self.id_pesquisador} "
            f"instituicao={self.id_instituicao}>"
        )
