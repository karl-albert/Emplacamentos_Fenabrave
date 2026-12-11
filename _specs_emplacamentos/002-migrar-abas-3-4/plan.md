# Plan 002 — Migração das Abas 3 e 4

## Readiness Gate
- Todas as colunas (`Mês`, `Ano`, `Canal`, `Tipo Veiculos`, `Tipo Combustivel`, `Marca`, `Modelo`) existem em `Base_Fenabrave.tmdl`.
- Todas as medidas (`Total Emplacamentos`, `Mes Referencia Emplacamentos`, `Modo_Exibicao_Ativo`, `Emplacamentos Elétricos`, `Emplacamentos Elétricos Puros`, `Emplacamentos Híbridos`, `Emplacamentos Combustão`, `Emplacamentos Motorizados`, `Emplacamentos Sem Info Combustível`, `% Eletrificação Emplacamentos`) existem em `Medidas.tmdl`.
- **Atenção na substituição de strings:** substituir `Qtd Elétricos Puros` antes de `Qtd Elétricos` para evitar colisão de prefixo.

## Arquivos Alvo
- Página 3 (`f99243b966fa1f446cee`): 7 slicers + 4 Denebs.
- Página 4 (`d79b9366662636463653`): 7 slicers + 5 Denebs (`ba5296d4a8f039c543fe` exige inspeção detalhada do `vegaSpec` para trocar `Regionais` por `Canal`).
