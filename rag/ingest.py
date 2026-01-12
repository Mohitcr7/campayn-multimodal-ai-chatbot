from openai import OpenAI
from config import OPENAI_API_KEY
import faiss
import numpy as np

client = OpenAI(api_key=OPENAI_API_KEY)

def load_knowledge(file_path):
    with open(file_path, "r") as f:
        text = f.read()
    return text.split("\n\n")

def create_faiss_index(chunks):
    embeddings = []

    for chunk in chunks:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )
        embeddings.append(response.data[0].embedding)

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    return index, embeddings, chunks

if __name__ == "__main__":
    chunks = load_knowledge("data/knowledge_base.txt")
    index, embeddings, texts = create_faiss_index(chunks)

    faiss.write_index(index, "rag/knowledge.index")

    np.save("rag/embeddings.npy", embeddings)
    np.save("rag/texts.npy", texts)

    print("✅ Knowledge base indexed with FAISS")