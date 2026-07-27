# 🤖 LangGraph RAG Chatbot

A beginner-friendly chatbot that answers questions from your own documents using **RAG (Retrieval-Augmented Generation)**.

Built with LangGraph, LangChain, FAISS, Google Gemini embeddings, Groq, and Streamlit.

## ✨ What this project does

Instead of answering only from the model’s general knowledge, this chatbot first searches your local documents for relevant information. It then uses that information as context to produce a helpful answer.

```mermaid
flowchart LR
    U["User question"] --> R["Retrieve relevant documents"]
    R --> F["FAISS vector database"]
    F --> C["Relevant context"]
    C --> L["Groq LLM"]
    L --> A["Answer in Streamlit chat"]
```

## 🛠️ Tech stack

- **LangGraph** — controls the RAG workflow
- **LangChain** — LLM and document integrations
- **FAISS** — local vector database
- **Google Gemini Embeddings** — converts text into vectors
- **Groq** — fast LLM inference
- **Streamlit** — chatbot user interface
- **uv** — Python dependency management

## 📁 Project structure

```text
Langgraph-RAG/
├── app.py              # Streamlit chatbot interface
├── agent.py            # LangGraph retrieval and answer workflow
├── ingest.py           # Creates the FAISS vector index
├── sample_docs/        # Add your .txt knowledge-base documents here
├── faiss_index/        # Generated FAISS index
├── experiments.ipynb   # Development/testing notebook
├── pyproject.toml      # Project dependencies
├── uv.lock             # Locked dependency versions
└── .env                # Local API keys — never commit this file
```

## 🚀 Getting started

### 1. Clone the repository

```bash
git clone https://github.com/pankaj332004/Langgraph-RAG.git
cd Langgraph-RAG
```

### 2. Install dependencies

This project uses `uv`.

```bash
uv sync
```

### 3. Add API keys

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

> Keep your API keys private. Never upload `.env` or print API keys in a notebook.

### 4. Add knowledge-base documents

Add one or more `.txt` files inside the `sample_docs/` folder.

Example:

```text
sample_docs/
├── rag.txt
├── langgraph.txt
└── embeddings.txt
```

### 5. Create the FAISS index

Run the ingestion script:

```bash
uv run python ingest.py
```

This splits the documents into chunks, creates embeddings, and saves the FAISS vector index in `faiss_index/`.

### 6. Run the chatbot

```bash
uv run streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## 💬 Example questions

- What is RAG?
- Explain vector embeddings.
- What is the role of FAISS in this project?
- What is LangGraph?
- How do transformer models work?

## 🔒 Security notes

- `.env` is excluded through `.gitignore`.
- Do not hardcode API keys in Python files.
- Do not use `print(GOOGLE_API_KEY)` or `print(GROQ_API_KEY)`.
- Clear Jupyter notebook outputs before committing.
- Revoke and replace an API key immediately if it is exposed.

## 📌 Future improvements

- Support PDF and DOCX document ingestion
- Display source documents with each answer
- Add chat-memory persistence
- Add streaming responses
- Deploy the app to Streamlit Community Cloud
## 🌐 Deployment with Streamlit Community Cloud

This chatbot can be deployed on Streamlit Community Cloud.

### 1. Push the project to GitHub

Make sure these files are included in your repository:

```text
app.py
agent.py
ingest.py
faiss_index/
sample_docs/
pyproject.toml
uv.lock
requirements.txt
```

Do not upload your `.env` file.

### 2. Remove Windows-only dependencies

Streamlit Community Cloud runs on Linux. Do not include `pywin32` in `pyproject.toml`, `uv.lock`, or `requirements.txt`.

Remove it locally with:

```bash
uv remove pywin32
```

### 3. Create the Streamlit app

1. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
2. Sign in with GitHub.
3. Click **Create app**.
4. Select this repository and the `main` branch.
5. Set the main file path to:

```text
app.py
```

6. In **Advanced settings**, select Python **3.12**.

### 4. Add secrets securely

In Streamlit's **Secrets** field, add:

```toml
GOOGLE_API_KEY = "your_google_api_key"
GROQ_API_KEY = "your_groq_api_key"
```

Never add API keys directly to source code, notebooks, or GitHub.

After deployment, Streamlit provides a public URL that you can share.

## 🔗 Live Demo

Try the deployed chatbot here:

[Open LangGraph RAG Chatbot](https://langgraph-rag-chatbot.streamlit.app)

## License

This project is created for learning and experimentation. Add a license before production use.