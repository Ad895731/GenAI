from typing import Literal

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)


class Review(BaseModel):
    key_themes: list[str] = Field(description="Main topics mentioned in the review")
    summary: str = Field(description="One-sentence summary")
    sentiment: Literal["pos", "neg", "neutral"]
    pros: list[str]
    cons: list[str]
    name: str | None = Field(default=None, description="Reviewer name, if given")


# Pydantic output validate karta hai. Result ke fields dot se access kar sakte hain.
structured_model = model.with_structured_output(Review)
result = structured_model.invoke(
    "Extract the details from this review. "
    "The headphones sound clear and last two days, but the buttons feel flimsy. "
    "I would still recommend them. Review by Meera."
)

print(result.model_dump())
print(result.sentiment)
