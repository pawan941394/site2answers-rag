# RAG-Based Chatbot · Gemini + Agno

> Crawl a site → embed chunks → retrieve top answers → chat with context.

![Flow](https://img.shields.io/badge/Flow-Crawl→Embed→Retrieve→Chat-1f6feb?style=for-the-badge)
![Stack](https://img.shields.io/badge/Stack-Gemini%20Embeddings%20%7C%20Agno%20Agent%20%7C%20crawl4ai-0ea5e9?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge)

```
┌──────────────┐   ┌───────────────┐   ┌───────────────┐   ┌────────────┐
│  Website     │→ │  Scrape (md)  │→ │ Embed (json)   │→ │  Chat (RAG) │
└──────────────┘   └───────────────┘   └───────────────┘   └────────────┘
```

## Quickstart
- Install
  ```bash
  pip install -r requirements.txt
  ```
- Configure key (preferred over hardcoding)
  ```bash
  setx GOOGLE_API_KEY "<your-key>"
  ```
- Run the pipeline
  ```bash
  python scrapper.py           # crawl → scrapping/scrape_output.txt
  python create_embeddings.py  # embed → scrapping/embeddings.json
  python retriver_Tool.py      # test retrieval (top 5)
  python ai.py                 # chat via Agno + RAG
  ```

## What Each Script Does
- `scrapper.py` — async crawl with crawl4ai, saves markdown to `scrapping/scrape_output.txt`.
- `create_embeddings.py` — chunks text, builds Gemini embeddings, writes `scrapping/embeddings.json`.
- `retriver_Tool.py` — loads embeddings, embeds a query, cosine-ranks results.
- `rag_tool.py` — wraps retrieval as `rag_query` for reuse (used by `ai.py`).
- `ai.py` — Agno agent (Gemini model) with `rag_search` tool for local-RAG answers.
- `scrapping/` — output folder for scrape + embeddings.

## Usage Notes
- Replace hardcoded keys with the env var before pushing to GitHub.
- Change the target URL in `scrapper.py` to crawl a different site.
- Default top_k is 5; tweak in `retriver_Tool.py` or `rag_tool.py`.

## Example Prompts
- Retriever CLI: `what are the services`
- Agno chat: "Summarize the services section using local embeddings."

## Troubleshooting
- **ValueError about task_type/title**: queries must use `task_type="retrieval_query"` without a title (already set).
- **Embeddings file not found**: run `scrapper.py` then `create_embeddings.py`.
- **Empty results**: ensure the crawl produced content and embeddings were saved.

## Next Steps
- Add a simple UI (Streamlit/Gradio) for chatting.
- Swap in FAISS/Chroma if the corpus grows.
