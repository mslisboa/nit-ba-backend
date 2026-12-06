"""Modelo ORM da entidade associativa ``pi_instituicao``.

Conforme ``docs/data-model.md`` §5.3.

A chave primária composta pelos três campos evita duplicar a mesma
relação e permite que uma instituição tenha diferentes papéis relacionados
à mesma PI.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, PrimaryKeyConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao import Instituicao
    from app.models.propriedade_intelectual import PropriedadeIntelectual


class PiInstituicao(Base):
    """Relação entre propriedade intelectual e instituição (N:N com papel)."""

    __tablename__ = "pi_instituicao"
    __table_args__ = (
        PrimaryKeyConstraint(
            "id_propriedade_intelectual",
            "id_instituicao",
            "papel",
            name="pk_pi_instituicao",
        ),
    )

    id_propriedade_intelectual: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("propriedade_intelectual.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_instituicao: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("instituicao.id", ondelete="CASCADE"),
        nullable=False,
    )
    papel: Mapped[str] = mapped_column(String(50), nullable=False)

    propriedade_intelectual: Mapped[PropriedadeIntelectual] = relationship(
        back_populates="instituicoes", foreign_keys=[id_propriedade_intelectual]
    )
    instituicao: Mapped[Instituicao] = relationship(
        back_populates="propriedade_intelectual", foreign_keys=[id_instituicao]
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return (
            f"<PiInstituicao pi={self.id_propriedade_intelectual} "
            f"instituicao={self.id_instituicao} papel={self.papel!r}>"
        )
