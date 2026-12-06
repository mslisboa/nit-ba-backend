"""Modelo ORM da entidade associativa ``nit_propriedade_intelectual``.

Conforme ``docs/data-model.md`` §5.4.

Tabela central da estratégia de validação: relaciona NITs a PIs
candidatas e registra o estado de validação.
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    ForeignKey,
    PrimaryKeyConstraint,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from sqlalchemy.sql.sqltypes import DateTime

from app.models import Base

if TYPE_CHECKING:
    from app.models.nit import Nit
    from app.models.propriedade_intelectual import PropriedadeIntelectual


class NitPropriedadeIntelectual(Base):
    """Associação candidata entre NIT e propriedade intelectual."""

    __tablename__ = "nit_propriedade_intelectual"
    __table_args__ = (
        PrimaryKeyConstraint(
            "id_nit",
            "id_propriedade_intelectual",
            name="pk_nit_propriedade_intelectual",
        ),
        CheckConstraint(
            "status_validacao IN ('PENDENTE', 'CONFIRMADA', 'NAO_CONFIRMADA', 'INCONCLUSIVA')",
            name="ck_nit_propriedade_intelectual_status_valido",
        ),
        CheckConstraint(
            "metodo_identificacao IN "
            "('VINCULO_PESQUISADOR', 'NOME_INVENTOR', 'VINCULO_INSTITUICAO')",
            name="ck_nit_propriedade_intelectual_metodo_identificacao_valido",
        ),
        CheckConstraint(
            "metodo_validacao IS NULL OR metodo_validacao IN "
            "('RELATORIO_NIT', 'VALIDACAO_MANUAL')",
            name="ck_nit_propriedade_intelectual_metodo_validacao_valido",
        ),
        CheckConstraint(
            "status_validacao NOT IN ('CONFIRMADA', 'NAO_CONFIRMADA') "
            "OR (metodo_validacao IS NOT NULL AND data_validacao IS NOT NULL)",
            name="ck_nit_propriedade_intelectual_validacao_obrigatoria",
        ),
    )

    id_nit: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("nit.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_propriedade_intelectual: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("propriedade_intelectual.id", ondelete="CASCADE"),
        nullable=False,
    )
    status_validacao: Mapped[str] = mapped_column(String(30), nullable=False)
    metodo_identificacao: Mapped[str] = mapped_column(String(40), nullable=False)
    metodo_validacao: Mapped[str | None] = mapped_column(String(40), nullable=True)
    data_identificacao: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    data_validacao: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    referencia_evidencia: Mapped[str | None] = mapped_column(String, nullable=True)
    observacao: Mapped[str | None] = mapped_column(String, nullable=True)

    nit: Mapped[Nit] = relationship(
        back_populates="propriedade_intelectual", foreign_keys=[id_nit]
    )
    propriedade_intelectual: Mapped[PropriedadeIntelectual] = relationship(
        back_populates="nits", foreign_keys=[id_propriedade_intelectual]
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return (
            f"<NitPropriedadeIntelectual nit={self.id_nit} "
            f"pi={self.id_propriedade_intelectual} status={self.status_validacao!r}>"
        )
