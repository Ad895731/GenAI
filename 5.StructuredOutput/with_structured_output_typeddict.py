from typing import Annotated, Literal, Optional, TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", vertexai=False)


class Review(TypedDict):
    key_themes: list[str]
    summary: str
    sentiment: Literal["pos", "neg", "neutral"]
    pros: list[str]
    cons: list[str]
    name: Annotated[Optional[str], None, "Reviewer name, if provided"]


# TypedDict output ke fields batata hai. Result ek Python dictionary milega.
structured_model = model.with_structured_output(Review)
result = structured_model.invoke(
    "Extract the details from this review. Leave out the name if it is missing. "
    "The headphones sound clear and last two days, but the buttons feel flimsy. "
    "I would still recommend them. Review by Meera."
)

print(result)
print(result.get("name"))
