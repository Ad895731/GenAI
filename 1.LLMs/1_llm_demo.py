from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-5.6-terra",
    use_responses_api=True,
    reasoning_effort="none",
)

result = llm.invoke("What is the capital of India")

print(result.text)
