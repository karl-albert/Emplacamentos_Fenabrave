# Spec 002 — Migrar Abas 3 (`3. Combustíveis`) e 4 (`4. Transição Elétrica`) para o Dataset de Emplacamentos

## 1. Objetivo
Migrar todos os slicers e visuais Deneb das páginas **3. Combustíveis** (`f99243b966fa1f446cee`) e **4. Transição Elétrica** (`d79b9366662636463653`) em `Emplacamentos.Report` para `Base_Fenabrave` e medidas de Emplacamentos em `Medidas.tmdl`.
*(A Aba 5 `5. Frota Total Atual` fica fora deste escopo e será tratada posteriormente.)*

## 2. Regras Definidas no Grill-Me
1. **Slicer `y=332` (Abas 3 e 4):** Converter em filtro de **`ANO`** (`Base_Fenabrave[Ano]`), seguindo o padrão da Aba 1 (`1. Emp_V_Geral`).
2. **Slicers laterais (Abas 3 e 4):**
   - `MÊS DE REFERÊNCIA` (`y=188`): `Frota[Mês Abrev]` → `Base_Fenabrave[Mês]`
   - `TIPO / ORIGEM` (`y=458`): `Base Higienizada[Tipo 1]` → `Base_Fenabrave[Canal]`
   - `TIPO DE VEÍCULO` (`y=534`): `Base Higienizada[Tipo 2]` → `Base_Fenabrave[Tipo Veiculos]`
   - `COMBUSTÍVEL` (`y=610`): `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`
   - `MARCA` (`y=686`): `Base Higienizada[Marca]` → `Base_Fenabrave[Marca]`
   - `MODELO` (`y=762`): `Base Higienizada[Modelo]` → `Base_Fenabrave[Modelo]`
3. **Aba 3 — `3. Combustíveis` (4 Denebs):**
   - `c1abc740b03d2d07fc2c` (Faixa KPI):
     - `Total Frota Nacional` → `Total Emplacamentos`
     - `Qtd Elétricos` → `Emplacamentos Elétricos`
     - `Qtd Combustão` → `Emplacamentos Combustão`
     - `Qtd Motorizados` → `Emplacamentos Motorizados`
     - `Qtd Sem Motor ou Indefinido` → `Emplacamentos Sem Info Combustível`
     - `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`
   - `2f2e1454c51a18b1fea9` (Ranking Combustíveis): `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`, `Qtd_Veiculos` → `Total Emplacamentos`, `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`.
   - `c535eb1da6c7002b48c4` (Resumo Combustíveis): `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`, `Quantidades` → `Total Emplacamentos`, `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`.
   - `2ab0e657514b79b70349` (Combustível por Tipo de Veículo): `Base Higienizada[Tipo 2]` → `Base_Fenabrave[Tipo Veiculos]`, `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`, `Quantidades` → `Total Emplacamentos`, `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`.
4. **Aba 4 — `4. Transição Elétrica` (5 Denebs):**
   - `4252535e3b1645af2a0f` (Faixa KPI):
     - `% Eletrificação` → `% Eletrificação Emplacamentos`
     - `Qtd Elétricos Puros` → `Emplacamentos Elétricos Puros`
     - `Qtd Híbridos` → `Emplacamentos Híbridos`
     - `Qtd Elétricos` → `Emplacamentos Elétricos`
     - `Qtd Combustão` → `Emplacamentos Combustão`
     - `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`
   - `f9ab5f50150d6983ceec` e `b02b53bc2854eb79ef35` (Evolução Mensal): `Frota[Mês]` → `Base_Fenabrave[Mês]`, `Modelos e Combustíveis[Tipo de Combustível]` → `Base_Fenabrave[Tipo Combustivel]`, `Quantidades` → `Total Emplacamentos`.
   - `3a31484dca9de51a0a34` (Marcas): `Base Higienizada[Marca]` → `Base_Fenabrave[Marca]`, `Qtd Elétricos` → `Emplacamentos Elétricos`, `Qtd Combustão` → `Emplacamentos Combustão`, `Mes_Referencia_Ativo` → `Mes Referencia Emplacamentos`.
   - `ba5296d4a8f039c543fe` (originalmente por `Regionais`): migrar dimensão `Depara_Municipios[Regionais]` → `Base_Fenabrave[Canal]`, adaptando o `vegaSpec` (título, labels e `datum.Regionais` → `datum.Canal`).

## 3. Critérios de Aceite
- Zero referências a `Base Higienizada`, `Frota`, `Depara_Municipios` ou `Modelos e Combustíveis` nas páginas 3 e 4.
- Todos os `visual.json` e `jsonSpec` Deneb válidos em JSON.
- 100% das colunas e medidas referenciadas existem em `Base_Fenabrave.tmdl` e `Medidas.tmdl`.
