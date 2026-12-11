from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# .env se Gemini API key load karo.
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)

template = PromptTemplate(
    template="Say hello to {name} in five different languages.",
    input_variables=["name"],
)

# Pehle {name} ki jagah value bharo, phir bana hua prompt Gemini ko bhejo.
prompt = template.invoke({"name": "Aditya"})
result = model.invoke(prompt)
print(result.text)
