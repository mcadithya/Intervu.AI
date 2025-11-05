from google import genai
from decouple import config
from pydantic import BaseModel

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key=config('GEMINI_API_KEY'))

class QA(BaseModel):
    question: str
    answer: str

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Give me ten question and answer for python interview?",
    config={
        "response_mime_type": "application/json",
        "response_schema": list[QA],
    },
)
print(response.text)


