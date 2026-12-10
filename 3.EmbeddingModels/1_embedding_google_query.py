from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
vector = embedding.embed_query("Delhi is the capital of India", output_dimensionality=768)

print(f"Dimensions: {len(vector)}")
print(f"First five values: {vector[:5]}")
