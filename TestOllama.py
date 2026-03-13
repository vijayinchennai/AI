import os
from pypdf import PdfReader
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

# 1. Extract text from PDF
reader = PdfReader(r"C:\Users\vijay\Downloads\Mammals.pdf")
documents = []
for page in reader.pages:
    text = page.extract_text()
    if text:
        documents.append(text)

# 2. Connect to persistent ChromaDB storage
client = chromadb.PersistentClient(path="C:/Users/vijay/chroma_db")

# 3. Use Ollama embeddings consistently
os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"
ollama_embed = OllamaEmbeddingFunction(model_name="nomic-embed-text")

# 4. Create a fresh collection (delete old one if needed)
try:
    client.delete_collection(name="pdf_docs")
except Exception:
    pass  # ignore if it doesn't exist

collection = client.create_collection(
    name="pdf_docs",
    embedding_function=ollama_embed
)

# 5. Add documents with embeddings
collection.add(
    documents=documents,
    ids=[str(i) for i in range(len(documents))]
)

print("Collection created successfully!")
print("Number of documents:", collection.count())
print("Collection name:", collection.name)
