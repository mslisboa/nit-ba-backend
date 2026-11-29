
# Modelo de Dados — Backend

## 1. Objetivo

Este documento define o modelo de dados canônico do módulo de integração estadual dos NITs da Bahia.

O modelo orienta:

- Criação das tabelas PostgreSQL;
- Definição de chaves primárias e estrangeiras;
- Definição de restrições;
- Implementação de relacionamentos;
- Criação de migrações;
- Consultas da API;
- Integração com o ETL.

O backend é responsável pela estrutura física e pelas migrações do banco principal.

O ETL deve utilizar este modelo como contrato para carregar os dados.

O modelo poderá evoluir conforme a inspeção das fontes reais, desde que alterações sejam documentadas e comunicadas aos demais repositórios.

## 2. Escopo

O banco contempla, nesta versão simplificada do MVP:

1. Instituições/ICTs;
2. NITs;
3. Pesquisadores e seus vínculos institucionais;
4. Propriedade Intelectual e seus participantes;
5. Associação validável entre NIT e Propriedade Intelectual;
6. Municípios e Territórios de Identidade;
7. Presença de instituições em municípios.

Não implementar nesta versão entidades relacionadas a:

- Transferência de Tecnologia;
- Contratos e licenciamentos;
- PROFNIT;
- Incubadoras e parques tecnológicos;
- Anúncios e eventos;
- Equipe dos NITs;
- Unidades institucionais detalhadas (campi, endereços e estrutura interna).

### 2.1 Simplificações em relação ao modelo anterior

Esta versão adota um modelo reduzido para o MVP:

- A tabela `unidade_institucional` não é utilizada. A presença de uma instituição em um município é representada pela tabela complementar `instituicao_municipio`.
- A instituição não mantém mais `id_municipio_sede`, `descricao`, `criado_em` nem `atualizado_em`.
- O NIT não mantém mais `id_municipio` nem `descricao`.
- O pesquisador não mantém mais `area_atuacao`.
- A Propriedade Intelectual não possui mais `id_nit`. A relação com o NIT passa a ser explicitada e validada em `nit_propriedade_intelectual`.
- As tabelas de procedência por lote (`fonte_dados` e `lote_importacao`) não fazem parte desta simplificação. A procedência é preservada pelos campos `identificador_badepi`, `data_atualizacao_fonte` e `referencia_evidencia`. A reintrodução de rastreio por lote deverá ser avaliada quando o ETL exigir.

## 3. Convenções gerais

Utilizar as seguintes convenções, salvo se o projeto existente possuir padrão diferente:

- Nomes de tabelas em snake_case;
- Identificadores internos com chave primária;
- Chaves estrangeiras explícitas;
- Nomes de colunas em snake_case;
- Datas em tipos apropriados do PostgreSQL;
- Valores categóricos controlados;
- Restrições de integridade no banco.

Não misturar nomenclaturas em português e inglês dentro do mesmo padrão sem necessidade.

### 3.1 Identificadores

Utilizar identificadores internos (`BIGINT`) para as entidades canônicas.

Os identificadores externos das fontes devem ser preservados em campos próprios e únicos quando disponíveis.

Não utilizar diretamente identificadores externos como chave primária sem justificativa.

O identificador interno deve permanecer estável mesmo quando o registro da fonte sofrer alterações.

## 4. Entidades principais

### 4.1 Tabela: instituicao

Armazena as instituições de ciência, tecnologia e inovação.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| nome | VARCHAR(250) | NOT NULL |
| sigla | VARCHAR(50) | NULL |
| tipo | VARCHAR(80) | NULL |
| natureza | VARCHAR(40) | NULL |
| site | TEXT | NULL |

A instituição pode existir sem NIT cadastrado.

A presença da instituição em municípios é representada em `instituicao_municipio`, não nesta tabela.

### 4.2 Tabela: nit

Armazena os Núcleos de Inovação Tecnológica.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| id_instituicao | BIGINT | FK, NOT NULL, UNIQUE |
| nome | VARCHAR(250) | NOT NULL |
| sigla | VARCHAR(50) | NULL |
| site | TEXT | NULL |
| email | VARCHAR(255) | NULL |
| situacao | VARCHAR(40) | NULL |

#### Regra obrigatória NIT–Instituição

Cada NIT deve estar associado a exatamente uma instituição.

Uma instituição pode possuir no máximo um NIT.

A implementação deve utilizar:

- Foreign Key de `nit.id_instituicao` para `instituicao.id`;
- `NOT NULL`;
- `UNIQUE`.

Não criar tabela associativa `nit_instituicao`.

A restrição `UNIQUE` garante que uma instituição não possa estar vinculada a múltiplos NITs.

A instituição poderá existir independentemente do NIT.

### 4.3 Tabela: pesquisador

Armazena os pesquisadores identificados nas fontes do Observatório/SIMCC.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| nome | VARCHAR(250) | NOT NULL |
| id_simcc | VARCHAR(100) | UNIQUE |
| id_lattes | VARCHAR(50) | UNIQUE |
| orcid | VARCHAR(30) | UNIQUE |

Os identificadores externos devem ser únicos quando disponíveis.

O nome não deve ser utilizado como identificador único.

Não armazenar CPF ou outros dados pessoais desnecessários.

Caso uma mesma pessoa apareça em diferentes fontes, buscar correspondência por identificadores confiáveis.

### 4.4 Tabela: propriedade_intelectual

Armazena as propriedades intelectuais importadas da BADEPI.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| identificador_badepi | VARCHAR(100) | NOT NULL, UNIQUE |
| titulo | TEXT | NULL |
| tipo_pi | VARCHAR(60) | NOT NULL |
| numero_processo | VARCHAR(80) | NULL |
| data_deposito | DATE | NULL |
| data_publicacao | DATE | NULL |
| situacao | VARCHAR(100) | NULL |
| data_atualizacao_fonte | DATE | NULL |

O campo `identificador_badepi` deve corresponder a uma identificação estável do registro na fonte. Caso os arquivos utilizados não ofereçam um identificador único, será necessário definir uma chave de correspondência confiável antes da implementação.

A modalidade da PI (`tipo_pi`) deve preservar a classificação fornecida pela BADEPI.

Não presumir que todas as modalidades possuem os mesmos campos.

Não estabelecer `UNIQUE` sobre `numero_processo` isoladamente sem verificar sua semântica na BADEPI.

#### Ausência de id_nit

Não armazenar `id_nit` diretamente nesta tabela.

Uma PI pode gerar associações candidatas com mais de um NIT, e cada associação precisa ser validada independentemente. Essa relação é representada em `nit_propriedade_intelectual` (seção 5.4).

### 4.5 Tabela: territorio_identidade

Armazena os Territórios de Identidade da Bahia.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| nome | VARCHAR(150) | NOT NULL |
| codigo | VARCHAR(30) | UNIQUE |

### 4.6 Tabela: municipio

Armazena os municípios e seu respectivo Território de Identidade.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| codigo_ibge | CHAR(7) | NOT NULL, UNIQUE |
| nome | VARCHAR(150) | NOT NULL |
| id_territorio_identidade | BIGINT | FK, NULL durante a preparação; NOT NULL após validação da referência |

A cardinalidade é 1:N: um território possui vários municípios, e cada município pertence a um território.

O código IBGE será a principal referência de integração entre fontes.

O campo `id_territorio_identidade` poderá permanecer nulo durante a preparação e validação inicial dos dados, até que a correspondência seja confirmada. Após a validação da base territorial, deve ser `NOT NULL`.

Não relacionar municípios a territórios apenas por semelhança textual.

## 5. Entidades associativas

### 5.1 Tabela: pesquisador_instituicao

Tabela associativa que representa o vínculo dos pesquisadores com as instituições.

| Campo | Tipo | Restrição |
|---|---|---|
| id_pesquisador | BIGINT | PK, FK |
| id_instituicao | BIGINT | PK, FK |
| tipo_vinculo | VARCHAR(80) | NULL |
| data_inicio | DATE | NULL |
| data_fim | DATE | NULL |

Cardinalidade: N:N entre pesquisadores e instituições.

As datas são opcionais, dependendo do que a fonte fornecer. São importantes para avaliar se o pesquisador estava vinculado à instituição na época do depósito da PI.

Para simplificar o MVP, a chave primária composta permite um único vínculo cadastrado por par pesquisador/instituição. Caso futuramente seja necessário representar diferentes períodos de vínculo, essa tabela poderá evoluir para suportar histórico (por exemplo, com um identificador próprio e unicidade sobre o período).

Aplicar `CHECK (data_fim IS NULL OR data_inicio IS NULL OR data_fim >= data_inicio)`.

Não assumir que todo vínculo identificado permanece ativo.

### 5.2 Tabela: pi_pesquisador

Relaciona as propriedades intelectuais aos seus inventores ou demais pesquisadores envolvidos.

| Campo | Tipo | Restrição |
|---|---|---|
| id | BIGINT | PK |
| id_propriedade_intelectual | BIGINT | FK, NOT NULL |
| id_pesquisador | BIGINT | FK, NULL |
| nome_inventor | VARCHAR(250) | NOT NULL |
| papel | VARCHAR(50) | NULL |
| ordem | SMALLINT | NULL |

Essa estrutura resolve uma questão importante: o inventor informado na BADEPI nem sempre será identificado no cadastro de pesquisadores.

Nesses casos, o registro continua sendo armazenado com seu nome original em `nome_inventor`, mas sem vínculo com `pesquisador` (`id_pesquisador` nulo).

Assim, não perdemos os inventores que não foram identificados pelo SIMCC.

Exemplos de `papel`: inventor, autor, criador, ou outro papel fornecido pela fonte.

Não duplicar o registro principal de PI para representar múltiplos participantes.

### 5.3 Tabela: pi_instituicao

Relaciona as propriedades intelectuais às instituições que aparecem como titulares, depositantes ou cotitulares.

| Campo | Tipo | Restrição |
|---|---|---|
| id_propriedade_intelectual | BIGINT | PK, FK |
| id_instituicao | BIGINT | PK, FK |
| papel | VARCHAR(50) | PK, NOT NULL |

A chave primária composta pelos três campos evita duplicar a mesma relação e permite que uma instituição tenha diferentes papéis relacionados à mesma PI, caso a fonte informe isso.

Exemplos de `papel`: titular, depositante, cotitular, ou outro papel fornecido pela fonte.

Importante: essa associação descreve a relação da instituição com a PI, mas não confirma que seu NIT participou do processo.

### 5.4 Tabela: nit_propriedade_intelectual

Tabela central da estratégia de validação.

Relaciona os NITs às propriedades intelectuais candidatas e registra o estado de validação.

| Campo | Tipo | Restrição |
|---|---|---|
| id_nit | BIGINT | PK, FK |
| id_propriedade_intelectual | BIGINT | PK, FK |
| status_validacao | VARCHAR(30) | NOT NULL |
| metodo_identificacao | VARCHAR(40) | NOT NULL |
| metodo_validacao | VARCHAR(40) | NULL |
| data_identificacao | TIMESTAMPTZ | NOT NULL |
| data_validacao | TIMESTAMPTZ | NULL |
| referencia_evidencia | TEXT | NULL |
| observacao | TEXT | NULL |

A chave primária composta (`id_nit`, `id_propriedade_intelectual`) impede que o mesmo NIT tenha duas associações duplicadas com a mesma PI.

#### Valores de status_validacao

| Valor | Significado |
|---|---|
| PENDENTE | Associação identificada automaticamente, aguardando validação. |
| CONFIRMADA | Existe evidência de que a PI passou pelo NIT. |
| NAO_CONFIRMADA | Existe evidência de que a PI não corresponde à atuação daquele NIT. |
| INCONCLUSIVA | As informações disponíveis não permitem uma conclusão. |

Aplicar `CHECK` restringindo `status_validacao` a esse conjunto.

#### Valores de metodo_identificacao

| Valor | Significado |
|---|---|
| VINCULO_PESQUISADOR | Associação candidata encontrada pelo vínculo entre inventor, pesquisador e instituição. |
| NOME_INVENTOR | Associação candidata encontrada por comparação de nomes, quando essa estratégia for utilizada. |
| VINCULO_INSTITUICAO | Associação candidata criada porque a PI está vinculada a uma instituição que possui NIT, independentemente da identificação do inventor. |

Aplicar `CHECK` restringindo `metodo_identificacao` a esse conjunto.

#### Valores de metodo_validacao

| Valor | Significado |
|---|---|
| RELATORIO_NIT | Validação a partir de uma comunicação encontrada no relatório. |
| VALIDACAO_MANUAL | Validação realizada por um responsável. |

Aplicar `CHECK` restringindo `metodo_validacao` ao conjunto, quando preenchido.

#### Evidência e observação

`referencia_evidencia` permite registrar, por exemplo, o nome do relatório, a página, a planilha ou a linha em que a comunicação foi encontrada.

Não é necessário armazenar a comunicação em uma tabela própria nesta versão.

#### Situação na associação

A situação de validação é registrada na associação, e não na propriedade intelectual. Dessa forma, a mesma PI pode ter situações diferentes para NITs diferentes.

### 5.5 Tabela: instituicao_municipio (complementar)

Permite registrar a presença de uma instituição em mais de um município sem criar, neste momento, uma tabela completa de campi ou unidades.

| Campo | Tipo | Restrição |
|---|---|---|
| id_instituicao | BIGINT | PK, FK |
| id_municipio | BIGINT | PK, FK |
| tipo_localizacao | VARCHAR(30) | PK, NOT NULL |

Exemplos de `tipo_localizacao`: `SEDE`, `CAMPUS`, `UNIDADE`.

A chave primária composta evita duplicar a mesma localização.

A presença de uma instituição em um município não determina automaticamente a localização de suas PIs nem o vínculo com o NIT.

## 6. Estratégia de identificação e validação NIT–PI

O vínculo entre uma PI e um NIT é tratado em duas etapas. A associação nunca é presumida pela titularidade da PI.

### 6.1 Etapa 1 — Identificação de PIs candidatas

1. Importar os pesquisadores e seus vínculos institucionais.
2. Importar as propriedades intelectuais da BADEPI.
3. Identificar os inventores de cada PI.
4. Cruzar os inventores com os pesquisadores cadastrados.
5. Identificar as instituições às quais esses pesquisadores estão vinculados e seus respectivos NITs.
6. Criar a associação entre a PI e o NIT em `nit_propriedade_intelectual`, com `status_validacao = PENDENTE`, `metodo_identificacao` correspondente e `data_identificacao` preenchida.

### 6.2 Etapa 2 — Validação das associações

1. Receber um relatório de determinado NIT.
2. Procurar as PIs candidatas correspondentes às comunicações de invenção.
3. Quando houver correspondência comprovada, alterar `status_validacao` para `CONFIRMADA`, preenchendo `metodo_validacao`, `data_validacao` e `referencia_evidencia`.
4. Quando houver evidência de que a PI não passou pelo NIT, marcar `NAO_CONFIRMADA`.
5. Quando as informações não permitirem conclusão, marcar `INCONCLUSIVA`.

### 6.3 Regras da estratégia

- A existência de uma PI vinculada à instituição não comprova o envolvimento do NIT.
- `pi_instituicao` descreve apenas a relação institucional com a PI.
- A criação de candidatos deve seguir exclusivamente as regras de identificação definidas.
- Toda associação criada automaticamente inicia como `PENDENTE`.
- A transição para `CONFIRMADA` ou `NAO_CONFIRMADA` exige evidência registrada.

## 7. Resumo dos relacionamentos e cardinalidades

| Relacionamento | Cardinalidade | Implementação |
|---|---|---|
| Instituição — NIT | 1:0..1 | FK única em `nit` |
| Instituição — Pesquisador | N:N | `pesquisador_instituicao` |
| PI — Pesquisador | N:N | `pi_pesquisador` (`id_pesquisador` opcional) |
| PI — Instituição | N:N | `pi_instituicao` |
| NIT — PI | N:N | `nit_propriedade_intelectual` |
| Território — Município | 1:N | FK em `municipio` |
| Instituição — Município | N:N | `instituicao_municipio` |

## 8. Restrições de integridade

Implementar as restrições no banco sempre que possível.

| Regra | Implementação |
|---|---|
| Uma instituição não pode possuir dois NITs | `UNIQUE (id_instituicao)` em `nit` |
| Uma PI não pode ser duplicada na BADEPI | `UNIQUE (identificador_badepi)` |
| Uma associação NIT–PI não pode ser duplicada | PK composta em `nit_propriedade_intelectual` |
| Inventores não identificados continuam registrados | `id_pesquisador` permite NULL em `pi_pesquisador` |
| Situação deve pertencer ao conjunto definido | `CHECK` em `status_validacao` |
| Não pode haver fim de vínculo anterior ao início | `CHECK` em `pesquisador_instituicao` |
| Relacionamento com o NIT não pode ser presumido pela titularidade | Criar associação candidata apenas pelas regras de identificação definidas |
| Associação confirmada ou não confirmada deve ter método e data de validação | `metodo_validacao` e `data_validacao` preenchidos quando `status_validacao` for `CONFIRMADA` ou `NAO_CONFIRMADA` |

### Identificadores

- `municipio.codigo_ibge` deve ser `UNIQUE`, `NOT NULL`;
- `propriedade_intelectual.identificador_badepi` deve ser `UNIQUE`, `NOT NULL`;
- identificadores externos confiáveis devem possuir restrições de unicidade adequadas;
- evitar `UNIQUE` sobre campos que possam legitimamente se repetir.

### Relacionamentos

- Todas as FKs devem respeitar integridade referencial.
- Entidades associativas devem impedir duplicações.
- Relacionamentos opcionais devem permanecer nulos quando não houver evidência.

### Dados ausentes

Distinguir:

- Zero;
- Não informado;
- Não disponível;
- Não aplicável.

Não utilizar zero como substituto de `NULL`.

## 9. Índices

Avaliar índices para campos frequentemente utilizados em filtros e relacionamentos.

Priorizar:

- Chaves estrangeiras;
- Nome de instituição;
- Nome de NIT;
- Nome de pesquisador;
- Código IBGE;
- Tipo de PI;
- Número de processo;
- Datas de depósito e publicação;
- `status_validacao` em `nit_propriedade_intelectual`.

Não criar índices indiscriminadamente.

A escolha deve considerar consultas reais e volume de registros.

## 10. Diagrama entidade-relacionamento

O modelo conceitual de referência é:

```mermaid
erDiagram
    INSTITUICAO ||--o| NIT : possui

    INSTITUICAO ||--o{ PESQUISADOR_INSTITUICAO : vincula

    PESQUISADOR ||--o{ PESQUISADOR_INSTITUICAO : vinculo

    PROPRIEDADE_INTELECTUAL ||--o{ PI_PESQUISADOR : envolve

    PESQUISADOR |o--o{ PI_PESQUISADOR : identifica

    PROPRIEDADE_INTELECTUAL ||--o{ PI_INSTITUICAO : envolve

    INSTITUICAO ||--o{ PI_INSTITUICAO : participa

    NIT ||--o{ NIT_PROPRIEDADE_INTELECTUAL : candidata

    PROPRIEDADE_INTELECTUAL ||--o{ NIT_PROPRIEDADE_INTELECTUAL : relacionada_a

    TERRITORIO_IDENTIDADE ||--o{ MUNICIPIO : abrange

    INSTITUICAO ||--o{ INSTITUICAO_MUNICIPIO : localiza

    MUNICIPIO ||--o{ INSTITUICAO_MUNICIPIO : abriga
```

## 11. Regras de modelagem

### Normalização

Evitar duplicação de dados.

Manter entidades independentes.

Utilizar tabelas associativas para relacionamentos N:N.

Não armazenar listas de identificadores em campos de texto ou arrays quando representarem relacionamentos entre entidades.

### Localização

A localização de uma instituição é representada pela tabela complementar `instituicao_municipio`.

O município determina seu Território de Identidade.

Não replicar o nome do território em todos os registros sem necessidade.

Não criar registros de localização apenas para preencher informações territoriais ausentes.

### Propriedade Intelectual

Manter um registro principal por ativo.

Representar titulares, depositantes, inventores e autores separadamente.

Não presumir vínculo do NIT sem evidência.

Preservar inventores mesmo quando não identificados como pesquisadores.

## 12. Procedência

A procedência dos dados deve ser preservada com os campos disponíveis no modelo:

- `propriedade_intelectual.identificador_badepi` e `data_atualizacao_fonte`;
- `nit_propriedade_intelectual.referencia_evidencia` para a evidência de validação;
- identificadores externos de pesquisador (`id_simcc`, `id_lattes`, `orcid`).

As tabelas `fonte_dados` e `lote_importacao` não fazem parte desta versão simplificada.

Caso o ETL passe a exigir rastreio por execução, período de referência ou arquivo de origem, essas tabelas deverão ser reavaliadas e documentadas antes da implementação.

## 13. Migrações

O backend é responsável pelas migrações do schema canônico.

Toda alteração estrutural deve possuir migração versionada.

Antes de criar ou modificar tabelas:

1. Verificar o schema existente.
2. Consultar as migrações anteriores.
3. Avaliar impacto no ETL.
4. Avaliar impacto na API.
5. Implementar migração.
6. Testar aplicação e reversão quando possível.

Não alterar diretamente o banco de produção.

Não permitir que o ETL controle as migrações do schema canônico.

## 14. Evolução do modelo

A estrutura apresentada representa o modelo de referência do MVP.

Os atributos definitivos devem ser ajustados após inspeção das fontes reais.

Qualquer alteração de cardinalidade, identificador ou entidade deve ser documentada.

O objetivo é manter um modelo consistente, normalizado e adequado à integração de diferentes fontes.
