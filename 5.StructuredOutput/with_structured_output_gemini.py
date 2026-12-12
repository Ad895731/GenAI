from typing import Literal

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)


class Review(BaseModel):
    summary: str
    sentiment: Literal["pos", "neg", "neutral"]


# Is example mein Gemini tool call ke arguments mein structured fields bhejta hai.
structured_model = model.with_structured_output(Review, method="function_calling")
result = structured_model.invoke(
    "Extract a summary and sentiment from this review. "
    "The headphones sound clear and last two days, but the buttons feel flimsy. "
    "I would still recommend them. Review by Meera."
)

print(result.model_dump())
