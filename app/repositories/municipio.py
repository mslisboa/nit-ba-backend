"""Repository da entidade ``municipio``.

Conforme ``docs/data-model.md`` §4.6.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Municipio
from app.repositories.base import BaseRepository
from app.schemas.municipio import MunicipioFilter


class MunicipioRepository(BaseRepository):
    """Acesso a dados de municípios."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, Municipio)

    def get(self, id: int) -> Municipio | None:
        """Busca município por ID, carregando seu território."""

        stmt = (
            select(Municipio)
            .where(Municipio.id == id)
            .options(selectinload(Municipio.territorio_identidade))
        )
        return self.session.execute(stmt).scalars().first()

    def get_by_codigo_ibge(self, codigo_ibge: str) -> Municipio | None:
        """Busca município pelo código IBGE."""

        stmt = select(Municipio).where(Municipio.codigo_ibge == codigo_ibge)
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "nome",
        filtros: MunicipioFilter | None = None,
    ) -> list[Municipio]:
        """Lista municípios com filtros opcionais e paginação."""

        stmt = select(Municipio).options(
            selectinload(Municipio.territorio_identidade)
        )
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Municipio.nome.ilike(like))
            if filtros.codigo_ibge:
                stmt = stmt.where(Municipio.codigo_ibge == filtros.codigo_ibge)
            if filtros.id_territorio_identidade is not None:
                stmt = stmt.where(
                    Municipio.id_territorio_identidade == filtros.id_territorio_identidade
                )
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(Municipio, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: MunicipioFilter | None = None) -> int:
        """Conta municípios aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(Municipio)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Municipio.nome.ilike(like))
            if filtros.codigo_ibge:
                stmt = stmt.where(Municipio.codigo_ibge == filtros.codigo_ibge)
            if filtros.id_territorio_identidade is not None:
                stmt = stmt.where(
                    Municipio.id_territorio_identidade == filtros.id_territorio_identidade
                )
        return self.session.execute(stmt).scalar_one()
