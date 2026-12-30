import os
from pathlib import Path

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

texts = [
    "Python is a popular programming language.",
    "Python is commonly used for AI and software development.",
    "A cat is sleeping on the sofa.",
]

vectors = embeddings.embed_documents(texts)
query_vector = embeddings.embed_query("What is Python used for?")

print("Number of texts:", len(vectors))
print("Embedding dimension:", len(vectors[0]))
print("Query embedding dimension:", len(query_vector))

print("\nText vectors:")
for text, vector in zip(texts, vectors):
    print(text)
    print("First 5 values:", vector[:5])
