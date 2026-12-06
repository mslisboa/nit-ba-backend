"""Repository base genérico.

Fornece operações CRUD comuns a todas as entidades e a base para
repositories específicos. Toda interação com o banco ocorre por meio
da sessão SQLAlchemy injetada.
"""

from __future__ import annotations

from typing import TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository:
    """Operações genéricas de leitura e gravação para um modelo."""

    def __init__(self, session: Session, model: type[ModelType]) -> None:
        self.session = session
        self.model = model

    def get(self, id: int) -> ModelType | None:
        """Busca um registro pelo identificador interno."""

        return self.session.get(self.model, id)

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 20,
        order_by: str | None = None,
    ) -> list[ModelType]:
        """Lista registros com paginação simples."""

        stmt = select(self.model).offset(offset).limit(limit)
        if order_by is not None:
            stmt = stmt.order_by(getattr(self.model, order_by))
        return list(self.session.execute(stmt).scalars().all())

    def count(self) -> int:
        """Retorna o total de registros da entidade."""

        from sqlalchemy import func

        stmt = select(func.count()).select_from(self.model)
        return self.session.execute(stmt).scalar_one()

    def create(self, **data) -> ModelType:
        """Cria um novo registro e o persiste."""

        instance = self.model(**data)
        self.session.add(instance)
        self.session.flush()
        return instance

    def update(self, instance: ModelType, **data) -> ModelType:
        """Atualiza campos de um registro existente."""

        for key, value in data.items():
            setattr(instance, key, value)
        self.session.add(instance)
        self.session.flush()
        return instance

    def delete(self, instance: ModelType) -> None:
        """Remove um registro do banco."""

        self.session.delete(instance)
        self.session.flush()
