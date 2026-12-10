from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
]
vectors = embedding.embed_documents(documents, output_dimensionality=768)

for document, vector in zip(documents, vectors, strict=True):
    print(f"{document} ({len(vector)} dimensions): {vector[:5]}")
