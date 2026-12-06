"""Service da entidade associativa ``nit_propriedade_intelectual``.

Conforme ``docs/data-model.md`` §5.4.

Gestão do ciclo de vida das associações candidatas entre NIT e PI:

- Toda associação criada automaticamente inicia como ``PENDENTE``.
- A transição para ``CONFIRMADA`` ou ``NAO_CONFIRMADA`` exige
  ``metodo_validacao``, ``data_validacao`` e ``referencia_evidencia``
  preenchidos (regra do banco via CHECK, reforçada aqui).
- A mesma PI pode ter situações diferentes para NITs diferentes.
"""

from __future__ import annotations

from datetime import UTC, datetime

from app.repositories import NitPropriedadeIntelectualRepository
from app.schemas.associativos import (
    NitPropriedadeIntelectualCreate,
    NitPropriedadeIntelectualRead,
    NitPropriedadeIntelectualUpdate,
)


class NitPropriedadeIntelectualService:
    """Regras de negócio para associações NIT–PI."""

    def __init__(self, repository: NitPropriedadeIntelectualRepository) -> None:
        self.repository = repository

    def get(
        self, id_nit: int, id_propriedade_intelectual: int
    ) -> NitPropriedadeIntelectualRead | None:
        """Busca uma associação pelo par NIT/PI (chave composta)."""

        instancia = self.repository.get(id_nit, id_propriedade_intelectual)
        if instancia is None:
            return None
        return NitPropriedadeIntelectualRead.model_validate(instancia)

    def list_by_nit(self, id_nit: int) -> list[NitPropriedadeIntelectualRead]:
        """Lista as PIs candidatas de um NIT."""

        registros = self.repository.list_by_nit(id_nit)
        return [NitPropriedadeIntelectualRead.model_validate(r) for r in registros]

    def list_by_pi(self, id_propriedade_intelectual: int) -> list[NitPropriedadeIntelectualRead]:
        """Lista os NITs candidatas de uma PI."""

        registros = self.repository.list_by_pi(id_propriedade_intelectual)
        return [NitPropriedadeIntelectualRead.model_validate(r) for r in registros]

    def list_pendentes(self) -> list[NitPropriedadeIntelectualRead]:
        """Lista todas as associações aguardando validação."""

        registros = self.repository.list_pendentes()
        return [NitPropriedadeIntelectualRead.model_validate(r) for r in registros]

    def criar_candidata(
        self, dados: NitPropriedadeIntelectualCreate
    ) -> NitPropriedadeIntelectualRead:
        """Cria uma associação candidata com status ``PENDENTE``.

        A etapa 1 da estratégia de identificação (data-model.md §6.1)
        determina o ``metodo_identificacao``. O status inicial é sempre
        ``PENDENTE`` e nunca é presumido pela titularidade da PI.
        """

        instancia = self.repository.create(
            id_nit=dados.id_nit,
            id_propriedade_intelectual=dados.id_propriedade_intelectual,
            status_validacao="PENDENTE",
            metodo_identificacao=dados.metodo_identificacao,
            metodo_validacao=dados.metodo_validacao,
            referencia_evidencia=dados.referencia_evidencia,
            observacao=dados.observacao,
            data_identificacao=datetime.now(UTC),
        )
        return NitPropriedadeIntelectualRead.model_validate(instancia)

    def atualizar_validacao(
        self,
        id_nit: int,
        id_propriedade_intelectual: int,
        dados: NitPropriedadeIntelectualUpdate,
    ) -> NitPropriedadeIntelectualRead | None:
        """Atualiza o status de validação de uma associação.

        A etapa 2 da estratégia (data-model.md §6.2) exige evidência:
        quando o status for ``CONFIRMADA`` ou ``NAO_CONFIRMADA``,
        ``metodo_validacao`` e ``referencia_evidencia`` são obrigatórios.
        """

        instancia = self.repository.get(id_nit, id_propriedade_intelectual)
        if instancia is None:
            return None

        update_data = dados.model_dump(exclude_unset=True)

        # Regra de negócio: confirmação/não-confirmação exige evidência.
        novo_status = update_data.get("status_validacao", instancia.status_validacao)
        if novo_status in ("CONFIRMADA", "NAO_CONFIRMADA"):
            if not update_data.get("metodo_validacao") and not instancia.metodo_validacao:
                raise ValueError(
                    "metodo_validacao é obrigatório para status CONFIRMADA ou NAO_CONFIRMADA"
                )
            if not update_data.get("referencia_evidencia") and not instancia.referencia_evidencia:
                raise ValueError(
                    "referencia_evidencia é obrigatório para status CONFIRMADA ou NAO_CONFIRMADA"
                )
            update_data["data_validacao"] = datetime.now(UTC)

        instancia_atualizada = self.repository.update(instancia, **update_data)
        return NitPropriedadeIntelectualRead.model_validate(instancia_atualizada)
