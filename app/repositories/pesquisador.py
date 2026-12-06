"""Repository da entidade ``pesquisador``.

Conforme ``docs/data-model.md`` §4.3.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Pesquisador
from app.repositories.base import BaseRepository
from app.schemas.pesquisador import PesquisadorFilter


class PesquisadorRepository(BaseRepository):
    """Acesso a dados de pesquisadores."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, Pesquisador)

    def get(self, id: int) -> Pesquisador | None:
        """Busca pesquisador por ID, carregando seus vínculos."""

        stmt = (
            select(Pesquisador)
            .where(Pesquisador.id == id)
            .options(selectinload(Pesquisador.instituicoes))
        )
        return self.session.execute(stmt).scalars().first()

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = "nome",
        filtros: PesquisadorFilter | None = None,
    ) -> list[Pesquisador]:
        """Lista pesquisadores com filtros opcionais e paginação."""

        stmt = select(Pesquisador).options(selectinload(Pesquisador.instituicoes))
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Pesquisador.nome.ilike(like))
            if filtros.id_simcc:
                stmt = stmt.where(Pesquisador.id_simcc == filtros.id_simcc)
            if filtros.id_lattes:
                stmt = stmt.where(Pesquisador.id_lattes == filtros.id_lattes)
            if filtros.orcid:
                stmt = stmt.where(Pesquisador.orcid == filtros.orcid)
        stmt = stmt.offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(Pesquisador, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self, *, filtros: PesquisadorFilter | None = None) -> int:
        """Conta pesquisadores aplicando os mesmos filtros da listagem."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(Pesquisador)
        if filtros is not None:
            if filtros.q:
                like = f"%{filtros.q}%"
                stmt = stmt.where(Pesquisador.nome.ilike(like))
            if filtros.id_simcc:
                stmt = stmt.where(Pesquisador.id_simcc == filtros.id_simcc)
            if filtros.id_lattes:
                stmt = stmt.where(Pesquisador.id_lattes == filtros.id_lattes)
            if filtros.orcid:
                stmt = stmt.where(Pesquisador.orcid == filtros.orcid)
        return self.session.execute(stmt).scalar_one()
