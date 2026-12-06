"""Models do ORM.

Todos os models devem ser importados aqui para que o ``autogenerate``
do Alembic enxergue o metadata completo de ``Base``.
"""

from app.core.database import Base
from app.models.instituicao import Instituicao  # noqa: F401
from app.models.instituicao_municipio import InstituicaoMunicipio  # noqa: F401
from app.models.municipio import Municipio  # noqa: F401
from app.models.nit import Nit  # noqa: F401
from app.models.nit_propriedade_intelectual import NitPropriedadeIntelectual  # noqa: F401
from app.models.pesquisador import Pesquisador  # noqa: F401
from app.models.pesquisador_instituicao import PesquisadorInstituicao  # noqa: F401
from app.models.pi_instituicao import PiInstituicao  # noqa: F401
from app.models.pi_pesquisador import PiPesquisador  # noqa: F401
from app.models.propriedade_intelectual import PropriedadeIntelectual  # noqa: F401
from app.models.territorio_identidade import TerritorioIdentidade  # noqa: F401

__all__ = [
    "Base",
    "Instituicao",
    "Nit",
    "Pesquisador",
    "PropriedadeIntelectual",
    "TerritorioIdentidade",
    "Municipio",
    "PesquisadorInstituicao",
    "PiPesquisador",
    "PiInstituicao",
    "NitPropriedadeIntelectual",
    "InstituicaoMunicipio",
]
