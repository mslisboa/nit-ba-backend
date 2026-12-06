"""Aplicação FastAPI do backend do módulo de integração estadual dos NITs da Bahia.

O backend disponibiliza APIs REST para consulta das informações integradas
sobre NITs, instituições, pesquisadores, propriedade intelectual,
municípios e territórios de identidade.

O schema canônico e suas migrações são de responsabilidade deste
repositório (ver ``docs/data-model.md``). A aplicação requer
``DATABASE_URL`` configurada para operar com o PostgreSQL.
"""

from fastapi import FastAPI

from app.api.routes import (
    associacoes_nit_pi,
    indicadores,
    instituicoes,
    municipios,
    nits,
    pesquisadores,
    propriedades_intelectuais,
    territorios,
)

app = FastAPI(
    title="NIT-BA Backend",
    version="0.1.0",
    description=(
        "API REST do módulo de integração estadual dos NITs da Bahia, "
        "integrado ao Observatório de CT&I da Bahia."
    ),
)


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Healthcheck da aplicação (liveness)."""

    return {"status": "ok"}


# Rotas do domínio com prefixo /api/v1 (architecture.md §7.1).
app.include_router(instituicoes.router, prefix="/api/v1")
app.include_router(nits.router, prefix="/api/v1")
app.include_router(pesquisadores.router, prefix="/api/v1")
app.include_router(propriedades_intelectuais.router, prefix="/api/v1")
app.include_router(municipios.router, prefix="/api/v1")
app.include_router(territorios.router, prefix="/api/v1")
app.include_router(associacoes_nit_pi.router, prefix="/api/v1")
app.include_router(indicadores.router, prefix="/api/v1")
