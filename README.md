# Personal Profile RAG API

This project is a small retrieval-augmented generation (RAG) API built with FastAPI, ChromaDB, and Ollama.

It takes the contents of `profile.txt`, converts each profile line into embeddings, stores them in a persistent Chroma vector database, and uses retrieval to answer questions about the profile.

## What We Built

We separated the project into three clear responsibilities:

- `vector_store.py`
  Creates the persistent Chroma client, connects the Ollama embedding model, and exposes the collection.

- `build_knowledge_base.py`
  Reads `profile.txt`, splits it into chunks, and inserts those chunks into the vector database.

- `main.py`
  Exposes the FastAPI `/ask` endpoint, retrieves the most relevant chunks from Chroma, and sends the augmented prompt to Ollama for the final answer.

## How The Flow Works

1. Write your profile content in `profile.txt`.
2. Run the indexing script to load the profile into Chroma.
3. Start the API.
4. Ask a question through `/ask`.
5. The API retrieves matching profile chunks and uses them as context for the LLM response.

## Project Structure

```text
rag-api/
|-- .gitignore
|-- README.md
|-- profile.txt
|-- vector_store.py
|-- build_knowledge_base.py
|-- main.py
`-- chroma_db/   # generated locally after indexing
```

## Requirements

- Python 3.12+
- Ollama running locally
- Ollama model for embeddings: `nomic-embed-text`
- Ollama chat model: `qwen2.5:0.5b`

## Install Dependencies

If you are using your local virtual environment:

```powershell
.\venv\Scripts\activate
pip install fastapi uvicorn chromadb ollama
```

## Start Ollama Models

Make sure Ollama is running on `http://localhost:11434`, then pull the models if needed:

```powershell
ollama pull nomic-embed-text
ollama pull qwen2.5:0.5b
```

## Build The Knowledge Base

This reads `profile.txt` and stores its chunks in the persistent Chroma database:

```powershell
.\venv\Scripts\python.exe build_knowledge_base.py
```

Expected result:

```text
Indexed 4 chunks from profile.txt
```

## Run The API

```powershell
.\venv\Scripts\uvicorn.exe main:app --reload
```

The API will usually be available at:

```text
http://127.0.0.1:8000
```

## Example Request

Open this in your browser or use curl:

```text
http://127.0.0.1:8000/ask?question=What%20is%20Kingsley%20learning%20about
```

## Notes

- `chroma_db/` is generated locally and is ignored by Git.
- `venv/` and `__pycache__/` are also ignored.
- Right now, `profile.txt` is chunked line by line.
- If you update `profile.txt`, run `build_knowledge_base.py` again to refresh the vector database.

## Suggested Repo Name

`personal-profile-rag-api`

## Suggested Repo Description

`A simple FastAPI RAG project that indexes a personal profile.txt file into ChromaDB with Ollama embeddings and answers questions from retrieved context.`
