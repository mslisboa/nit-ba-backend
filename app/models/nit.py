"""Modelo ORM da entidade ``nit``.

Conforme ``docs/data-model.md`` §4.2.

Cada NIT está associado a exatamente uma instituição; cada instituição
pode possuir no máximo um NIT (``UNIQUE`` em ``id_instituicao``).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao import Instituicao
    from app.models.nit_propriedade_intelectual import NitPropriedadeIntelectual


class Nit(Base):
    """Núcleo de Inovação Tecnológica."""

    __tablename__ = "nit"
    __table_args__ = (
        UniqueConstraint("id_instituicao", name="uq_nit_id_instituicao"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    id_instituicao: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("instituicao.id", ondelete="CASCADE"),
        nullable=False,
    )
    nome: Mapped[str] = mapped_column(String(250), nullable=False)
    sigla: Mapped[str | None] = mapped_column(String(50), nullable=True)
    site: Mapped[str | None] = mapped_column(Text, nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    situacao: Mapped[str | None] = mapped_column(String(40), nullable=True)

    instituicao: Mapped[Instituicao] = relationship(
        back_populates="nit", foreign_keys=[id_instituicao]
    )
    propriedade_intelectual: Mapped[list[NitPropriedadeIntelectual]] = relationship(
        back_populates="nit", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<Nit id={self.id} nome={self.nome!r}>"
