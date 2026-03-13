import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
import ollama

# Connect to persistent ChromaDB
client = chromadb.PersistentClient(path="C:/Users/vijay/chroma_db")

# Use the same embedding function
ollama_embed = OllamaEmbeddingFunction(model_name="nomic-embed-text")

# Get the collection
collection = client.get_collection(name="pdf_docs")

# Query for relevant chunks
results = collection.query(
    query_texts=["Title of Chapter 6"],
    n_results=3,
    include=["documents"]
)

# Build context from retrieved chunks
context_text = " ".join(results["documents"][0])

# Pass to Ollama for RAG answer
prompt = f"Answer the question based on this context only:\n{context_text}\n\nQuestion: Title of Chapter 6"
response = ollama.chat(model="llama2", messages=[{"role": "user", "content": prompt}])
print(prompt)
print(response["message"]["content"])