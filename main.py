import ollama
from fastapi import FastAPI
from vector_store import collection


app = FastAPI()


@app.get("/ask")
def ask(question: str):
    # RETRIEVE - find the 2 most relevant chunks from your knowledge base
    results = collection.query(query_texts=[question], n_results=2)
    # Combine the matching chunks into a single string.
    context = "\n\n".join(results["documents"][0])
    print(context)

    # AUGMENT - build a prompt based on the retrieved context.
    augmented_prompt = f"""use the following context to answer the question. If the context doesn't contain relevant information, say so.
    Context:
    {context}
    Question: {question}"""

    response = ollama.chat(
        model="qwen2.5:0.5b",
        messages=[{"role": "user", "content": augmented_prompt}],
    )

    return {
        "question": question,
        "context": context,
        "answer": response["message"]["content"],
    }
