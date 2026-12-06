"""Repositories do backend.

Encapsulam o acesso e as consultas ao banco de dados PostgreSQL.
Cada repository recebe a sessão SQLAlchemy e fornece operações de
persistência e listagem para sua entidade, sem regras de negócio
extensas (architecture.md §6.4).
"""

from app.repositories.associativos import (
    InstituicaoMunicipioRepository,
    NitPropriedadeIntelectualRepository,
    PesquisadorInstituicaoRepository,
    PiInstituicaoRepository,
    PiPesquisadorRepository,
)
from app.repositories.base import BaseRepository
from app.repositories.instituicao import InstituicaoRepository
from app.repositories.municipio import MunicipioRepository
from app.repositories.nit import NitRepository
from app.repositories.pesquisador import PesquisadorRepository
from app.repositories.propriedade_intelectual import PropriedadeIntelectualRepository
from app.repositories.territorio_identidade import TerritorioIdentidadeRepository

__all__ = [
    "BaseRepository",
    "InstituicaoRepository",
    "NitRepository",
    "PesquisadorRepository",
    "PropriedadeIntelectualRepository",
    "TerritorioIdentidadeRepository",
    "MunicipioRepository",
    "PesquisadorInstituicaoRepository",
    "PiPesquisadorRepository",
    "PiInstituicaoRepository",
    "NitPropriedadeIntelectualRepository",
    "InstituicaoMunicipioRepository",
]
