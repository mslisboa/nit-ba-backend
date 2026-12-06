"""Modelo ORM da entidade associativa ``pi_pesquisador``.

Conforme ``docs/data-model.md`` §5.2.

O inventor informado na BADEPI nem sempre será identificado no cadastro
de pesquisadores; nesses casos ``id_pesquisador`` permanece nulo, mas o
nome é preservado em ``nome_inventor``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.pesquisador import Pesquisador
    from app.models.propriedade_intelectual import PropriedadeIntelectual


class PiPesquisador(Base):
    """Participação de pesquisador/inventor em uma propriedade intelectual."""

    __tablename__ = "pi_pesquisador"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    id_propriedade_intelectual: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("propriedade_intelectual.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_pesquisador: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("pesquisador.id", ondelete="SET NULL"),
        nullable=True,
    )
    nome_inventor: Mapped[str] = mapped_column(String(250), nullable=False)
    papel: Mapped[str | None] = mapped_column(String(50), nullable=True)
    ordem: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)

    propriedade_intelectual: Mapped[PropriedadeIntelectual] = relationship(
        back_populates="pesquisadores", foreign_keys=[id_propriedade_intelectual]
    )
    pesquisador: Mapped[Pesquisador | None] = relationship(
        back_populates="propriedade_intelectual", foreign_keys=[id_pesquisador]
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return f"<PiPesquisador id={self.id} nome_inventor={self.nome_inventor!r}>"
