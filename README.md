# LangGraph RAG Chatbot

A simple AI/ML chatbot built with **Streamlit**, **LangGraph**, **FAISS**, **Google Gemini embeddings**, and **Groq**.

It uses Retrieval-Augmented Generation (RAG): the app retrieves relevant passages from local documents, then asks an LLM to answer using that context.

## Features

- Streamlit chat interface
- Local document search with FAISS
- Google Gemini embeddings for semantic retrieval
- LangGraph retrieval-and-generation workflow
- Groq LLM responses
- Session-based chat history

## How it works

1. Put `.txt` files in `sample_docs/`.
2. Run `ingest.py` to create a FAISS vector index.
3. For every question, the app retrieves the three most relevant chunks.
4. The LLM answers from the retrieved context.

## Project structure

```text
Langgraph-RAG/
├── app.py              # Streamlit interface
├── agent.py            # LangGraph RAG workflow
├── ingest.py           # FAISS index creation
├── sample_docs/        # Knowledge-base text files
├── faiss_index/        # Generated vector index
├── experiments.ipynb   # Development experiments
├── pyproject.toml      # Dependencies
└── .env                # Local API keys (do not commit)
```

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Groq API key
- Google AI / Gemini API key

## Setup

```bash
git clone https://github.com/YOUR-USERNAME/Langgraph-RAG.git
cd Langgraph-RAG
uv sync
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

## Build the knowledge base

Add `.txt` files to `sample_docs/`, then run:

```bash
uv run python ingest.py
```

## Run the chatbot

```bash
uv run streamlit run app.py
```

Open the local address shown in the terminal, normally `http://localhost:8501`.

## Example questions

- What is RAG?
- Explain embeddings in machine learning.
- What is the difference between LangChain and LangGraph?
- How do transformer models work?

## Security

- Keep keys only in `.env`.
- Never print API keys in a notebook or terminal.
- Clear notebook outputs before committing.
- Revoke and replace any accidentally exposed API key.

## License

This project is for learning and experimentation. Add a license before production use.
