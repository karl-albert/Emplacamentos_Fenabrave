# Spec 001 — Migrar Aba 2 (`2. Marcas & Modelos`) para o Dataset de Emplacamentos

## 1. Objetivo (O quê e Por quê)
Migrar todas as análises e filtros da página **2. Marcas & Modelos** (`a16e473eb66e1db58259`) em `Emplacamentos.Report` do modelo legado de Frota (`Base Higienizada`, `Frota`, `Depara_Municipios`, `Modelos e Combustíveis`) para o dataset de Emplacamentos (`Base_Fenabrave` e medidas de Emplacamentos em `Medidas`).

## 2. Escopo e Regras de Negócio
1. **Remover filtro de Região:** O visual `e0231f903231c84fac6d` (`REGIÃO` / `Depara_Municipios[Regionais]`) deve ser removido da página, pois o dataset `Base_Fenabrave` não possui divisão regional. (A tabela `Depara_Municipios` permanece no `SemanticModel` porque `Frota` ainda a utiliza.)
2. **Reorientar os demais slicers** para os campos equivalentes de `Base_Fenabrave`:
   - `MÊS DE REFERÊNCIA` (`d8e147fd8414fffed349`): `Frota[Mês Abrev]` → `Base_Fenabrave[Mês]`
   - Slicer `Tipo 1` (`1a44435737b9d7c27130`): `Base Higienizada[Tipo 1]` → `Base_Fenabrave[Canal]` (alinhado ao padrão da Aba 1 `1. Emp_V_Geral`)
   - Slicer `Tipo 2` (`162f1a92a29af9a04eca`): `Base Higienizada[Tipo 2]` → `Base_Fenabrave[Tipo Veiculos]`
   - Slicer `Combustível` (`db1041a11771fb00300e`): `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`
   - Slicer `Marca` (`56f9ac933f544321b36d`): `Base Higienizada[Marca]` → `Base_Fenabrave[Marca]`
   - Slicer `Modelo` (`02682fffcf3e4c9bf8b4`): `Base Higienizada[Modelo]` → `Base_Fenabrave[Modelo]`
3. **Reorientar os 2 visuais Deneb** da página:
   - Ranking/Pareto de Marcas (`4745e7e3f3fadb3e23c3`):
     - `Base Higienizada[Marca]` → `Base_Fenabrave[Marca]`
     - `Medidas[Quantidades]` → `Medidas[Total Emplacamentos]`
     - `Medidas[Mes_Referencia_Ativo]` → `Medidas[Mes Referencia Emplacamentos]`
     - `Medidas[Modo_Exibicao_Ativo]` → mantido
   - Ranking/Pareto de Modelos (`950385da287da1a9a9ba`):
     - `Base Higienizada[Marca]` → `Base_Fenabrave[Marca]`
     - `Base Higienizada[Modelo]` → `Base_Fenabrave[Modelo]`
     - `Medidas[Qtd_Veiculos]` → `Medidas[Total Emplacamentos]`
     - `Medidas[Mes_Referencia_Ativo]` → `Medidas[Mes Referencia Emplacamentos]`
     - `Medidas[Modo_Exibicao_Ativo]` → mantido

## 3. Critérios de Aceite
- Nenhum visual na página `a16e473eb66e1db58259` referencia `Base Higienizada`, `Frota`, `Depara_Municipios` ou `Modelos e Combustíveis`.
- O visual de filtro `REGIÃO` (`e0231f903231c84fac6d`) não existe mais na página.
- Todos os `visual.json` da página são JSON válidos e todas as referências de colunas/medidas existem em `Base_Fenabrave.tmdl` e `Medidas.tmdl`.
- Os `vegaSpec` dos dois Denebs usam exatamente os nomes das medidas/colunas migradas.
