"""Dependências de injeção para as rotas da API.

Fornece repositories e services instanciados com a sessão do banco,
garantindo que as rotas não contenham regras de negócio ou consultas
diretas (architecture.md §6.1).
"""

from __future__ import annotations

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories import (
    InstituicaoRepository,
    MunicipioRepository,
    NitPropriedadeIntelectualRepository,
    NitRepository,
    PesquisadorRepository,
    PropriedadeIntelectualRepository,
    TerritorioIdentidadeRepository,
)
from app.services import (
    IndicadoresService,
    InstituicaoService,
    MunicipioService,
    NitPropriedadeIntelectualService,
    NitService,
    PesquisadorService,
    PropriedadeIntelectualService,
    TerritorioIdentidadeService,
)


def get_instituicao_repository(session: Session = Depends(get_db)) -> InstituicaoRepository:
    return InstituicaoRepository(session)


def get_nit_repository(session: Session = Depends(get_db)) -> NitRepository:
    return NitRepository(session)


def get_pesquisador_repository(session: Session = Depends(get_db)) -> PesquisadorRepository:
    return PesquisadorRepository(session)


def get_propriedade_intelectual_repository(
    session: Session = Depends(get_db),
) -> PropriedadeIntelectualRepository:
    return PropriedadeIntelectualRepository(session)


def get_territorio_identidade_repository(
    session: Session = Depends(get_db),
) -> TerritorioIdentidadeRepository:
    return TerritorioIdentidadeRepository(session)


def get_municipio_repository(session: Session = Depends(get_db)) -> MunicipioRepository:
    return MunicipioRepository(session)


def get_nit_pi_repository(
    session: Session = Depends(get_db),
) -> NitPropriedadeIntelectualRepository:
    return NitPropriedadeIntelectualRepository(session)


def get_instituicao_service(
    repository: InstituicaoRepository = Depends(get_instituicao_repository),
) -> InstituicaoService:
    return InstituicaoService(repository)


def get_nit_service(
    repository: NitRepository = Depends(get_nit_repository),
) -> NitService:
    return NitService(repository)


def get_pesquisador_service(
    repository: PesquisadorRepository = Depends(get_pesquisador_repository),
) -> PesquisadorService:
    return PesquisadorService(repository)


def get_propriedade_intelectual_service(
    repository: PropriedadeIntelectualRepository = Depends(
        get_propriedade_intelectual_repository
    ),
) -> PropriedadeIntelectualService:
    return PropriedadeIntelectualService(repository)


def get_territorio_identidade_service(
    repository: TerritorioIdentidadeRepository = Depends(get_territorio_identidade_repository),
) -> TerritorioIdentidadeService:
    return TerritorioIdentidadeService(repository)


def get_municipio_service(
    repository: MunicipioRepository = Depends(get_municipio_repository),
) -> MunicipioService:
    return MunicipioService(repository)


def get_nit_pi_service(
    repository: NitPropriedadeIntelectualRepository = Depends(get_nit_pi_repository),
) -> NitPropriedadeIntelectualService:
    return NitPropriedadeIntelectualService(repository)


def get_indicadores_service(
    instituicao_repository: InstituicaoRepository = Depends(get_instituicao_repository),
    nit_repository: NitRepository = Depends(get_nit_repository),
    pesquisador_repository: PesquisadorRepository = Depends(get_pesquisador_repository),
    propriedade_intelectual_repository: PropriedadeIntelectualRepository = Depends(
        get_propriedade_intelectual_repository
    ),
    territorio_repository: TerritorioIdentidadeRepository = Depends(
        get_territorio_identidade_repository
    ),
    municipio_repository: MunicipioRepository = Depends(get_municipio_repository),
    nit_pi_repository: NitPropriedadeIntelectualRepository = Depends(
        get_nit_pi_repository
    ),
) -> IndicadoresService:
    return IndicadoresService(
        instituicao_repository=instituicao_repository,
        nit_repository=nit_repository,
        pesquisador_repository=pesquisador_repository,
        propriedade_intelectual_repository=propriedade_intelectual_repository,
        territorio_repository=territorio_repository,
        municipio_repository=municipio_repository,
        nit_pi_repository=nit_pi_repository,
    )
