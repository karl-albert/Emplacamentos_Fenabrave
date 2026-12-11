# Spec 003 — Agente RAG Mínimo (Fenabrave / Frota + Gemini + Quadrinho Flutuante)

## 1. Objetivo
Criar um agente RAG mínimo local conectado aos dados reais de **Emplacamentos (Fenabrave)** e **Frota Nacional**, usando **Gemini API** para geração de respostas e um **quadrinho flutuante *always-on-top*** sobre o Power BI Desktop acionado por atalho de teclado.

## 2. Arquitetura (3 Etapas)
1. **Recuperação (Retriever):**
   - Base `emplacamentos`: carregada de `000_Bases\Fenabrave_Ranking_Automoveis_Mensal.xlsx` em cache local DuckDB (`rag_cache.duckdb`).
   - Base `frota`: resumo agregado por `UF`, `Região`, `Ano Fabricação` e `Marca Modelo` a partir de `000_Bases\Frota\` (processado em cache DuckDB para resposta instantânea).
   - Para perguntas numéricas: gera query `SELECT` segura para DuckDB e recupera os dados reais exatos.
2. **Aumento (Augmentation):**
   - Combina a pergunta do usuário + schema/regras + resultado exato da consulta DuckDB.
3. **Geração (Generation):**
   - Envia o contexto aumentado para a API do **Gemini** (`gemini-2.5-flash`) via `GEMINI_API_KEY`, respondendo estritamente com base nos dados recuperados.

## 3. Interface e Atalho
- Janela flutuante compacta em `tkinter` (`#06111F`, *always-on-top*, fecha/oculta com `Esc`).
- Atalho global Windows (`RegisterHotKey`): **`Ctrl + Alt + R`** (nota: `Win + R` é reservado pelo Windows para o diálogo "Executar", então `Ctrl + Alt + R` alterna o quadrinho sem conflito; além disso, um atalho `.bat` permite abrir pelo próprio `Win + R`).

## 4. Critérios de Aceite
- Cache DuckDB de `emplacamentos` construído e consultável em <1s.
- Validador SQL bloqueia qualquer comando que não seja `SELECT`.
- Testes automatizados (`test_rag_core.py`) passando 100%.
- Widget abre/fecha via `Ctrl + Alt + R` e responde perguntas usando `GEMINI_API_KEY`.
