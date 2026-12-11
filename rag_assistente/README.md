# Assistente RAG Mínimo — Fenabrave & Frota (Gemini)

## 1. Configurar sua chave Gemini
Crie um arquivo `.env` nesta pasta com:
```env
GEMINI_API_KEY=sua_chave_aqui
```
*(Ou defina a variável de ambiente `GEMINI_API_KEY` no Windows.)*

## 2. Iniciar o quadrinho flutuante
Execute `iniciar_rag.bat` (ou `python widget.py`).

- **Atalho global sobre o Power BI:** **`Win + Y`** abre e fecha o quadrinho flutuante.
- **`Esc`:** oculta o quadrinho mantendo ele rodando em segundo plano.
- Na 1ª execução, ele cria `rag_cache.duckdb` com os dados da Fenabrave e o resumo da Frota Nacional; nas próximas vezes abre instantaneamente.
