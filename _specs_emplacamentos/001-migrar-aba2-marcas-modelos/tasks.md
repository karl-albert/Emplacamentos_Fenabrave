# Tasks 001 — Migração da Aba 2 (`2. Marcas & Modelos`)

- [x] **T1 (Readiness Gate):** Inspecionar todos os visuais da página `a16e473eb66e1db58259` e validar campos em `Base_Fenabrave.tmdl` e `Medidas.tmdl`.
- [x] **T2:** Remover o visual de filtro `REGIÃO` (`e0231f903231c84fac6d`).
- [x] **T3:** Reorientar os 6 slicers da página para `Base_Fenabrave` (removendo referências a `Frota`, `Base Higienizada` e `Modelos e Combustíveis`).
- [x] **T4:** Reorientar os 2 visuais Deneb (`4745e7e3f3fadb3e23c3` e `950385da287da1a9a9ba`) para `Base_Fenabrave` e medidas de Emplacamentos (tanto `queryState` quanto `vegaSpec`).
- [x] **T5 (Verificação):** Rodar script de integridade PBIR ↔ TMDL confirmando JSON válido, 0 referências a tabelas de Frota na página 2 e 100% de colunas/medidas existentes no modelo.
