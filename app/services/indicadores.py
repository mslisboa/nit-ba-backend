"""Service de indicadores do backend.

Conforme ``docs/architecture.md`` §7.1 e §2.

Os indicadores agregam informações do modelo canônico para o frontend,
explicitando sempre os critérios de atribuição (ex.: localização por
``instituicao_municipio``, não por titularidade de PI).
"""

from __future__ import annotations

from app.repositories import (
    InstituicaoRepository,
    MunicipioRepository,
    NitPropriedadeIntelectualRepository,
    NitRepository,
    PesquisadorRepository,
    PropriedadeIntelectualRepository,
    TerritorioIdentidadeRepository,
)


class IndicadoresService:
    """Regras de negócio para indicadores consolidados."""

    def __init__(
        self,
        instituicao_repository: InstituicaoRepository,
        nit_repository: NitRepository,
        pesquisador_repository: PesquisadorRepository,
        propriedade_intelectual_repository: PropriedadeIntelectualRepository,
        territorio_repository: TerritorioIdentidadeRepository,
        municipio_repository: MunicipioRepository,
        nit_pi_repository: NitPropriedadeIntelectualRepository,
    ) -> None:
        self.instituicao_repository = instituicao_repository
        self.nit_repository = nit_repository
        self.pesquisador_repository = pesquisador_repository
        self.propriedade_intelectual_repository = propriedade_intelectual_repository
        self.territorio_repository = territorio_repository
        self.municipio_repository = municipio_repository
        self.nit_pi_repository = nit_pi_repository

    def resumo(self) -> dict:
        """Indicadores gerais do módulo."""

        return {
            "total_instituicoes": self.instituicao_repository.count(),
            "total_nits": self.nit_repository.count(),
            "total_pesquisadores": self.pesquisador_repository.count(),
            "total_propriedade_intelectual": self.propriedade_intelectual_repository.count(),
            "total_territorios": self.territorio_repository.count(),
            "total_municipios": self.municipio_repository.count(),
            "associacoes_nit_pi_pendentes": len(self.nit_pi_repository.list_pendentes()),
        }

    def indicadores_territoriais(self) -> list[dict]:
        """Distribuição territorial de municípios por território."""

        # Carrega todos os territórios com seus municípios para evitar N+1.
        territorios = self.territorio_repository.list(order_by="nome")
        resultado = []
        for territorio in territorios:
            municipios = self.municipio_repository.list(
                filtros=None,
                order_by="nome",
            )
            # Filtra em memória pelo território (pode ser otimizado no
            # repository quando o volume crescer).
            municipios_do_territorio = [
                m for m in municipios if m.id_territorio_identidade == territorio.id
            ]
            resultado.append(
                {
                    "territorio_id": territorio.id,
                    "territorio_nome": territorio.nome,
                    "codigo": territorio.codigo,
                    "total_municipios": len(municipios_do_territorio),
                }
            )
        return resultado

    def indicadores_propriedade_intelectual(self) -> dict:
        """Indicadores de propriedade intelectual por modalidade e status de validação."""

        total_pi = self.propriedade_intelectual_repository.count()
        pendentes = len(self.nit_pi_repository.list_pendentes())

        # Agrupamento por tipo_pi (carrega em memória; otimizar com SQL
        # quando o volume justificar).
        todos = self.propriedade_intelectual_repository.list(order_by="tipo_pi")
        por_modalidade: dict[str, int] = {}
        for pi in todos:
            por_modalidade[pi.tipo_pi] = por_modalidade.get(pi.tipo_pi, 0) + 1

        return {
            "total_propriedade_intelectual": total_pi,
            "associacoes_nit_pi_pendentes": pendentes,
            "por_modalidade": por_modalidade,
        }
