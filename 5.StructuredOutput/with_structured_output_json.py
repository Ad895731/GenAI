from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)

# JSON Schema mein properties se types aur required se zaroori fields set karo.
json_schema = {
    "title": "Review",
    "type": "object",
    "properties": {
        "key_themes": {"type": "array", "items": {"type": "string"}},
        "summary": {"type": "string"},
        "sentiment": {"type": "string", "enum": ["pos", "neg", "neutral"]},
        "pros": {"type": "array", "items": {"type": "string"}},
        "cons": {"type": "array", "items": {"type": "string"}},
        "name": {"type": ["string", "null"]},
    },
    "required": ["key_themes", "summary", "sentiment", "pros", "cons"],
}

structured_model = model.with_structured_output(json_schema, method="json_schema")
result = structured_model.invoke(
    "Extract the details from this review. "
    "The headphones sound clear and last two days, but the buttons feel flimsy. "
    "I would still recommend them. Review by Meera."
)

# LangChain JSON response parse karke Python dict deta hai.
print(result)
