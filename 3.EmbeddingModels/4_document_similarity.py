import numpy as np
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
dimensions = 768

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting.",
    "MS Dhoni is a former Indian captain known for his calm finishing.",
    "Sachin Tendulkar holds many batting records in international cricket.",
    "Rohit Sharma is known for his double centuries in one-day cricket.",
    "Jasprit Bumrah is an Indian fast bowler known for his yorkers.",
]
query = "Tell me about Bumrah"

document_vectors = embedding.embed_documents(documents, output_dimensionality=dimensions)
query_vector = embedding.embed_query(query, output_dimensionality=dimensions)

# One query gives one row with a similarity score for each document.
scores = cosine_similarity([query_vector], document_vectors)[0]
best_index = np.argmax(scores)

print(f"Query: {query}")
print(f"Best match: {documents[best_index]}")
print(f"Cosine similarity: {scores[best_index]:.4f}")
