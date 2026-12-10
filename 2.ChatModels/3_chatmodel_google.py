import os
from getpass import getpass

from dotenv import load_dotenv
from langchain_core.exceptions import ModelAuthenticationError
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = (
    os.getenv("GOOGLE_API_KEY", "").strip()
    or os.getenv("GEMINI_API_KEY", "").strip()
)
if not api_key:
    api_key = getpass("Gemini API key: ").strip()
if not api_key:
    raise SystemExit("No Gemini API key entered.")

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", api_key=api_key, vertexai=False
)
try:
    result = model.invoke("What is the capital of India?")
except ModelAuthenticationError:
    raise SystemExit(
        "Gemini rejected the API key. Check that it is active in Google AI Studio "
        "and enabled for the Generative Language API, then try again."
    ) from None

print(result.text)
