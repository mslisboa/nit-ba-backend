"""Schemas Pydantic do backend.

Responsável pela validação e serialização dos dados de entrada e saída da API.
Não retornar objetos ORM diretamente (architecture.md §6.2).
"""

from app.schemas.associativos import (
    InstituicaoMunicipioCreate,
    InstituicaoMunicipioRead,
    NitPropriedadeIntelectualCreate,
    NitPropriedadeIntelectualRead,
    NitPropriedadeIntelectualUpdate,
    PesquisadorInstituicaoCreate,
    PesquisadorInstituicaoRead,
    PiInstituicaoCreate,
    PiInstituicaoRead,
    PiPesquisadorCreate,
    PiPesquisadorRead,
)
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.instituicao import (
    InstituicaoCreate,
    InstituicaoFilter,
    InstituicaoRead,
    InstituicaoUpdate,
)
from app.schemas.municipio import (
    MunicipioCreate,
    MunicipioFilter,
    MunicipioRead,
    MunicipioUpdate,
)
from app.schemas.nit import NitCreate, NitFilter, NitRead, NitUpdate
from app.schemas.pesquisador import (
    PesquisadorCreate,
    PesquisadorFilter,
    PesquisadorRead,
    PesquisadorUpdate,
)
from app.schemas.propriedade_intelectual import (
    PropriedadeIntelectualCreate,
    PropriedadeIntelectualFilter,
    PropriedadeIntelectualRead,
    PropriedadeIntelectualUpdate,
)
from app.schemas.territorio_identidade import (
    TerritorioIdentidadeCreate,
    TerritorioIdentidadeFilter,
    TerritorioIdentidadeRead,
    TerritorioIdentidadeUpdate,
)

__all__ = [
    # Common
    "PaginationParams",
    "PageResponse",
    # Instituicao
    "InstituicaoCreate",
    "InstituicaoRead",
    "InstituicaoUpdate",
    "InstituicaoFilter",
    # Nit
    "NitCreate",
    "NitRead",
    "NitUpdate",
    "NitFilter",
    # Pesquisador
    "PesquisadorCreate",
    "PesquisadorRead",
    "PesquisadorUpdate",
    "PesquisadorFilter",
    # PropriedadeIntelectual
    "PropriedadeIntelectualCreate",
    "PropriedadeIntelectualRead",
    "PropriedadeIntelectualUpdate",
    "PropriedadeIntelectualFilter",
    # TerritorioIdentidade
    "TerritorioIdentidadeCreate",
    "TerritorioIdentidadeRead",
    "TerritorioIdentidadeUpdate",
    "TerritorioIdentidadeFilter",
    # Municipio
    "MunicipioCreate",
    "MunicipioRead",
    "MunicipioUpdate",
    "MunicipioFilter",
    # Associativos
    "PesquisadorInstituicaoCreate",
    "PesquisadorInstituicaoRead",
    "PiPesquisadorCreate",
    "PiPesquisadorRead",
    "PiInstituicaoCreate",
    "PiInstituicaoRead",
    "NitPropriedadeIntelectualCreate",
    "NitPropriedadeIntelectualRead",
    "NitPropriedadeIntelectualUpdate",
    "InstituicaoMunicipioCreate",
    "InstituicaoMunicipioRead",
]
