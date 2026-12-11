from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("google_api_key")
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )


response = llm.invoke("tell about sankranti festival in india in 100 words")

print(response.content)


print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)
print("Model used       :", response.model_name)