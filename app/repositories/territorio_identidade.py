"""Repository da entidade ``territorio_identidade``.

Conforme ``docs/data-model.md`` §4.5.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import TerritorioIdentidade
from app.repositories.base import BaseRepository
from app.schemas.territorio_identidade import TerritorioIdentidadeFilter


class TerritorioIdentidadeRepository(BaseRepository):
    """Acesso a dados de territórios de identidade."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, TerritorioIdentidade)

    def get(self, id: int) -> TerritorioIdentidade | None:
        """Busca território por ID, carregando seus municípios."""

        stmt = (
            select(TerritorioIdentidade)
            .where(TerritorioIdentidade.id == id)
            .options(selectinload(TerritorioIdentidade.municipios))
        )
        return self.session.execute(stmt).scalars().first()

    def get_by_codigo(self, codigo: str) -> TerritorioIdentidade | None:
        """Busca território pelo código de referência."""

        stmt = select(TerritorioIdentidade).where(
            TerritorioIdentidade.codigo == codigo
        )
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "nome",
        filtros: TerritorioIdentidadeFilter | None = None,
    ) -> list[TerritorioIdentidade]:
        """Lista territórios com filtros opcionais e paginação."""

        stmt = select(TerritorioIdentidade).options(
            selectinload(TerritorioIdentidade.municipios)
        )
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(TerritorioIdentidade.nome.ilike(like))
            if filtros.codigo:
                stmt = stmt.where(TerritorioIdentidade.codigo == filtros.codigo)
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(TerritorioIdentidade, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: TerritorioIdentidadeFilter | None = None) -> int:
        """Conta territórios aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(TerritorioIdentidade)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(TerritorioIdentidade.nome.ilike(like))
            if filtros.codigo:
                stmt = stmt.where(TerritorioIdentidade.codigo == filtros.codigo)
        return self.session.execute(stmt).scalar_one()
