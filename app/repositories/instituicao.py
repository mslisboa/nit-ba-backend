"""Repository da entidade ``instituicao``.

Conforme ``docs/data-model.md`` §4.1.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Instituicao
from app.repositories.base import BaseRepository
from app.schemas.instituicao import InstituicaoFilter


class InstituicaoRepository(BaseRepository):
    """Acesso a dados de instituições."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, Instituicao)

    def get(self, id: int) -> Instituicao | None:
        """Busca instituição por ID, carregando seu NIT."""

        stmt = (
            select(Instituicao)
            .where(Instituicao.id == id)
            .options(selectinload(Instituicao.nit))
        )
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "nome",
        filtros: InstituicaoFilter | None = None,
    ) -> list[Instituicao]:
        """Lista instituições com filtros opcionais e paginação."""

        stmt = select(Instituicao).options(selectinload(Instituicao.nit))
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Instituicao.nome.ilike(like))
            if filtros.tipo:
                stmt = stmt.where(Instituicao.tipo == filtros.tipo)
            if filtros.natureza:
                stmt = stmt.where(Instituicao.natureza == filtros.natureza)
            if filtros.sigla:
                stmt = stmt.where(Instituicao.sigla == filtros.sigla)
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(Instituicao, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: InstituicaoFilter | None = None) -> int:
        """Conta instituições aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(Instituicao)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Instituicao.nome.ilike(like))
            if filtros.tipo:
                stmt = stmt.where(Instituicao.tipo == filtros.tipo)
            if filtros.natureza:
                stmt = stmt.where(Instituicao.natureza == filtros.natureza)
            if filtros.sigla:
                stmt = stmt.where(Instituicao.sigla == filtros.sigla)
        return self.session.execute(stmt).scalar_one()
