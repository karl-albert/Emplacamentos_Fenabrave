# Plan 001 — Migração da Aba 2 (`2. Marcas & Modelos`)

## Readiness Gate (Validado contra TMDL)
- `Base_Fenabrave.tmdl` contém: `Mês`, `Canal`, `Tipo Veiculos`, `Tipo Combustivel`, `Marca`, `Modelo`.
- `Medidas.tmdl` contém: `Total Emplacamentos`, `Mes Referencia Emplacamentos`, `Modo_Exibicao_Ativo`.

## Arquivos Alvo
Pasta: `Emplacamentos.Report\definition\pages\a16e473eb66e1db58259\visuals\`
1. **Remover diretório:** `e0231f903231c84fac6d\` (slicer `REGIÃO`).
2. **Atualizar slicers (`visual.json`):**
   - `d8e147fd8414fffed349\visual.json` (`MÊS DE REFERÊNCIA`)
   - `1a44435737b9d7c27130\visual.json` (`Canal`)
   - `162f1a92a29af9a04eca\visual.json` (`Tipo Veiculos`)
   - `db1041a11771fb00300e\visual.json` (`Tipo Combustivel`)
   - `56f9ac933f544321b36d\visual.json` (`Marca`)
   - `02682fffcf3e4c9bf8b4\visual.json` (`Modelo`)
3. **Atualizar Denebs (`visual.json`):**
   - `4745e7e3f3fadb3e23c3\visual.json` (Marcas)
   - `950385da287da1a9a9ba\visual.json` (Modelos)
