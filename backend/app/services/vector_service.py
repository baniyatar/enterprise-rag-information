import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()
collection = client.create_collection("docs")

def add_documents(chunks):
    embeddings = model.encode(chunks).tolist()
    ids = [str(i) for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings, ids=ids)

def query_documents(question):
    embedding = model.encode([question]).tolist()
    results = collection.query(query_embeddings=embedding, n_results=3)
    return results["documents"][0]