"""Services do backend.

Responsáveis pelas regras de negócio. Recebem os repositories (que
encapsulam o acesso ao banco) e devolvem dados serializados pelos
schemas Pydantic — nunca objetos ORM diretamente
(architecture.md §6.5).
"""

from app.services.base import BaseService
from app.services.indicadores import IndicadoresService  # noqa: F401
from app.services.instituicao import InstituicaoService  # noqa: F401
from app.services.municipio import MunicipioService  # noqa: F401
from app.services.nit import NitService  # noqa: F401
from app.services.nit_propriedade_intelectual import (  # noqa: F401
    NitPropriedadeIntelectualService,
)
from app.services.pesquisador import PesquisadorService  # noqa: F401
from app.services.propriedade_intelectual import (  # noqa: F401
    PropriedadeIntelectualService,
)
from app.services.territorio_identidade import TerritorioIdentidadeService  # noqa: F401

__all__ = [
    "BaseService",
    "InstituicaoService",
    "NitService",
    "PesquisadorService",
    "PropriedadeIntelectualService",
    "TerritorioIdentidadeService",
    "MunicipioService",
    "NitPropriedadeIntelectualService",
    "IndicadoresService",
]
