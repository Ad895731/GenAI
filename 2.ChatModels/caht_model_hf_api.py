import os
from getpass import getpass

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN", "").strip() or os.getenv("HF_TOKEN", "").strip()
if not api_token:
    api_token = getpass("Hugging Face token: ").strip()
if not api_token:
    raise SystemExit("A Hugging Face token is required.")

llm = HuggingFaceEndpoint(
    huggingfacehub_api_token=api_token,

    repo_id="deepseek-ai/DeepSeek-V4.1-Flash",
    task="text-generation",
    provider="auto",
)
model = ChatHuggingFace(llm=llm)
result = model.invoke("What is the capital of India?")
print(result)
