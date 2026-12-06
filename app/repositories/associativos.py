"""Repositories das entidades associativas.

Conforme ``docs/data-model.md`` §5.1 a §5.5.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import (
    InstituicaoMunicipio,
    NitPropriedadeIntelectual,
    PesquisadorInstituicao,
    PiInstituicao,
    PiPesquisador,
)
from app.repositories.base import BaseRepository


class PesquisadorInstituicaoRepository(BaseRepository):
    """Vínculo entre pesquisador e instituição (N:N)."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, PesquisadorInstituicao)

    def get(self, id_pesquisador: int, id_instituicao: int) -> PesquisadorInstituicao | None:
        """Busca vínculo pelo par pesquisador/instituição (chave composta)."""

        return self.session.get(
            PesquisadorInstituicao, (id_pesquisador, id_instituicao)
        )

    def list_by_pesquisador(self, id_pesquisador: int) -> list[PesquisadorInstituicao]:
        """Lista vínculos de um pesquisador."""

        stmt = select(PesquisadorInstituicao).where(
            PesquisadorInstituicao.id_pesquisador == id_pesquisador
        )
        return list(self.session.execute(stmt).scalars().all())

    def list_by_instituicao(self, id_instituicao: int) -> list[PesquisadorInstituicao]:
        """Lista vínculos de uma instituição."""

        stmt = select(PesquisadorInstituicao).where(
            PesquisadorInstituicao.id_instituicao == id_instituicao
        )
        return list(self.session.execute(stmt).scalars().all())


class PiPesquisadorRepository(BaseRepository):
    """Participação de pesquisador/inventor em uma PI."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, PiPesquisador)

    def list_by_pi(self, id_propriedade_intelectual: int) -> list[PiPesquisador]:
        """Lista participantes de uma PI."""

        stmt = select(PiPesquisador).where(
            PiPesquisador.id_propriedade_intelectual == id_propriedade_intelectual
        )
        return list(self.session.execute(stmt).scalars().all())


class PiInstituicaoRepository(BaseRepository):
    """Relação entre PI e instituição (N:N com papel)."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, PiInstituicao)

    def list_by_pi(self, id_propriedade_intelectual: int) -> list[PiInstituicao]:
        """Lista instituições relacionadas a uma PI."""

        stmt = select(PiInstituicao).where(
            PiInstituicao.id_propriedade_intelectual == id_propriedade_intelectual
        )
        return list(self.session.execute(stmt).scalars().all())


class NitPropriedadeIntelectualRepository(BaseRepository):
    """Associação candidata entre NIT e PI (validação)."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, NitPropriedadeIntelectual)

    def get(
        self, id_nit: int, id_propriedade_intelectual: int
    ) -> NitPropriedadeIntelectual | None:
        """Busca associação pelo par NIT/PI (chave composta)."""

        return self.session.get(
            NitPropriedadeIntelectual, (id_nit, id_propriedade_intelectual)
        )

    def list_by_nit(self, id_nit: int) -> list[NitPropriedadeIntelectual]:
        """Lista PIs candidatas de um NIT."""

        stmt = select(NitPropriedadeIntelectual).where(
            NitPropriedadeIntelectual.id_nit == id_nit
        )
        return list(self.session.execute(stmt).scalars().all())

    def list_by_pi(self, id_propriedade_intelectual: int) -> list[NitPropriedadeIntelectual]:
        """Lista NITs candidatas de uma PI."""

        stmt = select(NitPropriedadeIntelectual).where(
            NitPropriedadeIntelectual.id_propriedade_intelectual == id_propriedade_intelectual
        )
        return list(self.session.execute(stmt).scalars().all())

    def list_pendentes(self) -> list[NitPropriedadeIntelectual]:
        """Lista associações com status PENDENTE."""

        stmt = select(NitPropriedadeIntelectual).where(
            NitPropriedadeIntelectual.status_validacao == "PENDENTE"
        )
        return list(self.session.execute(stmt).scalars().all())


class InstituicaoMunicipioRepository(BaseRepository):
    """Presença de instituição em município (N:N com tipo de localização)."""

    def __init__(self, session: Session) -> None:
        super().__init__(session, InstituicaoMunicipio)

    def get(
        self, id_instituicao: int, id_municipio: int, tipo_localizacao: str
    ) -> InstituicaoMunicipio | None:
        """Busca presença pela chave composta tripla."""

        return self.session.get(
            InstituicaoMunicipio, (id_instituicao, id_municipio, tipo_localizacao)
        )

    def list_by_instituicao(self, id_instituicao: int) -> list[InstituicaoMunicipio]:
        """Lista municípios de presença de uma instituição."""

        stmt = select(InstituicaoMunicipio).where(
            InstituicaoMunicipio.id_instituicao == id_instituicao
        )
        return list(self.session.execute(stmt).scalars().all())
