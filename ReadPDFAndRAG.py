from pypdf import PdfReader
import os

reader = PdfReader(r'C:\Users\vijay\Downloads\Mammals.pdf')
documents = []

for page in reader.pages:
    text = page.extract_text()
    if text:
        documents.append(text)

print(documents)

import chromadb
from chromadb.utils import embedding_functions

# Connect to Chroma
import chromadb

# Choose a folder where you want Chroma to store collections
client = chromadb.PersistentClient(path="C:/Users/vijay/chroma_db")

# Create or get the collection
collection = client.get_or_create_collection(name="pdf_docs")


from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
ollama_embed = OllamaEmbeddingFunction(model_name="nomic-embed-text")
embeddings = [ollama_embed(doc) for doc in documents]


# Add PDF text chunks

# Add documents
os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"
collection.add(
    documents=documents,
    ids=[str(i) for i in range(len(documents))],
    embeddings=[ollama_embed([doc])[0] for doc in documents]

)
print(collection.count())
print(collection.name)
