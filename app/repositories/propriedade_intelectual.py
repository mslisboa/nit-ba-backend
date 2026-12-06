"""Repository da entidade ``propriedade_intelectual``.

Conforme ``docs/data-model.md`` §4.4.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import PropriedadeIntelectual
from app.repositories.base import BaseRepository
from app.schemas.propriedade_intelectual import PropriedadeIntelectualFilter


class PropriedadeIntelectualRepository(BaseRepository):
    """Acesso a dados de propriedade intelectual."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, PropriedadeIntelectual)

    def get(self, id: int) -> PropriedadeIntelectual | None:
        """Busca PI por ID, carregando seus participantes."""

        stmt = (
            select(PropriedadeIntelectual)
            .where(PropriedadeIntelectual.id == id)
            .options(
                selectinload(PropriedadeIntelectual.pesquisadores),
                selectinload(PropriedadeIntelectual.instituicoes),
            )
        )
        return self.session.execute(stmt).scalars().first()

    def get_by_identificador_badepi(
        self, identificador_badepi: str
    ) -> PropriedadeIntelectual | None:
        """Busca PI pelo identificador original da BADEPI."""

        stmt = select(PropriedadeIntelectual).where(
            PropriedadeIntelectual.identificador_badepi == identificador_badepi
        )
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "titulo",
        filtros: PropriedadeIntelectualFilter | None = None,
    ) -> list[PropriedadeIntelectual]:
        """Lista PIs com filtros opcionais e paginação."""

        stmt = select(PropriedadeIntelectual).options(
            selectinload(PropriedadeIntelectual.pesquisadores),
            selectinload(PropriedadeIntelectual.instituicoes),
        )
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(PropriedadeIntelectual.titulo.ilike(like))
            if filtros.tipo_pi:
                stmt = stmt.where(PropriedadeIntelectual.tipo_pi == filtros.tipo_pi)
            if filtros.numero_processo:
                stmt = stmt.where(
                    PropriedadeIntelectual.numero_processo == filtros.numero_processo
                )
            if filtros.situacao:
                stmt = stmt.where(PropriedadeIntelectual.situacao == filtros.situacao)
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(PropriedadeIntelectual, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: PropriedadeIntelectualFilter | None = None) -> int:
        """Conta PIs aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(PropriedadeIntelectual)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(PropriedadeIntelectual.titulo.ilike(like))
            if filtros.tipo_pi:
                stmt = stmt.where(PropriedadeIntelectual.tipo_pi == filtros.tipo_pi)
            if filtros.numero_processo:
                stmt = stmt.where(
                    PropriedadeIntelectual.numero_processo == filtros.numero_processo
                )
            if filtros.situacao:
                stmt = stmt.where(PropriedadeIntelectual.situacao == filtros.situacao)
        return self.session.execute(stmt).scalar_one()
