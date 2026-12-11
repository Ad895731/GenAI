from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Flash mein temperature set kar sakte hain. Zyada temperature se variation badh sakta hai.
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash", temperature=1.5, vertexai=False
)

result = model.invoke("Write a five-line poem about cricket.")
print(result.text)
