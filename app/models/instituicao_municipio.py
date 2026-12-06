"""Modelo ORM da entidade associativa complementar ``instituicao_municipio``.

Conforme ``docs/data-model.md`` §5.5.

Permite registrar a presença de uma instituição em mais de um município
sem criar uma tabela completa de campi ou unidades.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, PrimaryKeyConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base

if TYPE_CHECKING:
    from app.models.instituicao import Instituicao
    from app.models.municipio import Municipio


class InstituicaoMunicipio(Base):
    """Presença de uma instituição em um município (N:N com tipo de localização)."""

    __tablename__ = "instituicao_municipio"
    __table_args__ = (
        PrimaryKeyConstraint(
            "id_instituicao",
            "id_municipio",
            "tipo_localizacao",
            name="pk_instituicao_municipio",
        ),
    )

    id_instituicao: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("instituicao.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_municipio: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("municipio.id", ondelete="CASCADE"),
        nullable=False,
    )
    tipo_localizacao: Mapped[str] = mapped_column(String(30), nullable=False)

    instituicao: Mapped[Instituicao] = relationship(
        back_populates="municipios", foreign_keys=[id_instituicao]
    )
    municipio: Mapped[Municipio] = relationship(
        back_populates="instituicoes", foreign_keys=[id_municipio]
    )

    def __repr__(self) -> str:  # pragma: no cover - auxiliar de depuração
        return (
            f"<InstituicaoMunicipio instituicao={self.id_instituicao} "
            f"municipio={self.id_municipio} tipo={self.tipo_localizacao!r}>"
        )
