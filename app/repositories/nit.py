"""Repository da entidade ``nit``.

Conforme ``docs/data-model.md`` §4.2.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Nit
from app.repositories.base import BaseRepository
from app.schemas.nit import NitFilter


class NitRepository(BaseRepository):
    """Acesso a dados de NITs."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, Nit)

    def get(self, id: int) -> Nit | None:
        """Busca NIT por ID, carregando a instituição relacionada."""

        stmt = (
            select(Nit)
            .where(Nit.id == id)
            .options(selectinload(Nit.instituicao))
        )
        return self.session.execute(stmt).scalars().first()

    def get_by_instituicao(self, id_instituicao: int) -> Nit | None:
        """Busca NIT pelo ID da instituição (relação 1:0..1)."""

        stmt = select(Nit).where(Nit.id_instituicao == id_instituicao)
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "nome",
        filtros: NitFilter | None = None,
    ) -> list[Nit]:
        """Lista NITs com filtros opcionais e paginação."""

        stmt = select(Nit).options(selectinload(Nit.instituicao))
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Nit.nome.ilike(like))
            if filtros.id_instituicao is not None:
                stmt = stmt.where(Nit.id_instituicao == filtros.id_instituicao)
            if filtros.sigla:
                stmt = stmt.where(Nit.sigla == filtros.sigla)
            if filtros.situacao:
                stmt = stmt.where(Nit.situacao == filtros.situacao)
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(Nit, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: NitFilter | None = None) -> int:
        """Conta NITs aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(Nit)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Nit.nome.ilike(like))
            if filtros.id_instituicao is not None:
                stmt = stmt.where(Nit.id_instituicao == filtros.id_instituicao)
            if filtros.sigla:
                stmt = stmt.where(Nit.sigla == filtros.sigla)
            if filtros.situacao:
                stmt = stmt.where(Nit.situacao == filtros.situacao)
        return self.session.execute(stmt).scalar_one()
