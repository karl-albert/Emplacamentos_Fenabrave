# Plan 003 — Agente RAG Mínimo

## Arquivos a Criar em `002_Projeto\rag_assistente\`
1. `rag_core.py` — Cache DuckDB (`emplacamentos` + resumo `frota`), validador SQL `SELECT`-only, cliente Gemini REST API (`urllib.request`), pipeline de 3 etapas (Recuperação -> Aumento -> Geração).
2. `widget.py` — Quadrinho flutuante `tkinter` dark (`#06111F`), *always-on-top*, atalho global Windows `Ctrl + Alt + R` via `ctypes.windll.user32.RegisterHotKey`, histórico curto de pergunta/resposta.
3. `test_rag_core.py` — Testes unitários (TDD) cobrindo segurança SQL, carga do Excel da Fenabrave em DuckDB e consulta de agregação real.
4. `iniciar_rag.bat` + `README.md` — Como configurar `GEMINI_API_KEY` e iniciar o quadrinho flutuante.
