# Constituição do Projeto — `Emplacamentos_Fenabrave.pbip`

## 1. Propósito e Escopo
- **Projeto:** `Emplacamentos_Fenabrave.pbip` (`Emplacamentos_Fenabrave.SemanticModel` + `Emplacamentos_Fenabrave.Report`) *(anteriormente `Emplacamentos.pbip`)*.
- **Isolamento:** Nenhuma alteração deste processo deve modificar `Frota_Nacional_Senatram.pbip` (anteriormente `Veiculos.pbip`) ou outros `.pbip` irmãos, salvo solicitação explícita.
- **Fonte de Dados Principal (Emplacamentos):** Tabela `Base_Fenabrave` e medidas de Emplacamentos em `Medidas.tmdl`.
  - Tabelas legadas de Frota (`Frota`, `Frota Total Atual`, `Base Higienizada`, `Depara_Municipios`) permanecem no modelo apenas enquanto outras páginas/cálculos dependerem delas; novos visuais e páginas migradas de Emplacamentos **não** devem referenciar tabelas de Frota.

## 2. Regras de Modelagem e PBIR
- **Integridade PBIR ↔ TMDL:** Toda coluna ou medida referenciada em `visual.json` (incluindo `queryState`, `filterConfig`, `objects` e specs Deneb `vegaSpec`) deve existir exatamente com o mesmo nome no `.tmdl` correspondente.
- **Deneb (Vega / Vega-Lite):**
  - Sempre manter sincronia entre `query.queryState.dataset.projections` e os campos (`datum["..."]`, `field: "..."`) dentro do `vegaSpec`.
  - Não alterar layout/identidade visual sem especificação.
- **Filtros:** Como `Base_Fenabrave` não possui divisão regional, páginas migradas para Emplacamentos não devem conter filtro de `Regionais`.

## 3. Fluxo de Trabalho (BMAD + Spec Kit + Superpowers)
- **Quick Flow:** Ajustes pontuais de cor, texto, formatação ou fix isolado -> checagem -> edição -> validação de integridade.
- **Full Flow:** Migração ou criação de página, novas medidas complexas ou alteração de relacionamentos -> `spec.md` -> `plan.md` -> **Readiness Gate** (confirmar colunas/medidas no TMDL) -> `tasks.md` -> execução -> verificação.
- **Verificação Obrigatória:** Nenhuma tarefa é encerrada sem validar JSONs PBIR, ausência de referências quebradas e consistência com as medidas do TMDL.
