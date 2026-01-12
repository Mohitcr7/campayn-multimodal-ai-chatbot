import faiss
import numpy as np
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

index = faiss.read_index("rag/knowledge.index")
texts = np.load("rag/texts.npy", allow_pickle=True)

def retrieve_context(query, k=3):
    embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    ).data[0].embedding

    D, I = index.search(
        np.array([embedding]).astype("float32"),
        k
    )

    return "\n".join([texts[i] for i in I[0]])