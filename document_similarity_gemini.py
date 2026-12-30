import os
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings


load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing. Add it to the .env file.")

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=api_key,
)

documents = [
    "Python is used for artificial intelligence and machine learning.",
    "Python is a programming language for software development.",
    "Cats are small domesticated animals.",
]

query = "Which programming language is used for AI development?"

document_vectors = embeddings.embed_documents(documents)
query_vector = embeddings.embed_query(query)


def cosine_similarity(vector_a, vector_b):
    a = np.array(vector_a)
    b = np.array(vector_b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


results = []
for document, vector in zip(documents, document_vectors):
    similarity = cosine_similarity(query_vector, vector)
    results.append((similarity, document))

results.sort(reverse=True)

print("Query:", query)
print("\nDocument similarity:")
for similarity, document in results:
    print(f"{similarity:.4f}  {document}")
