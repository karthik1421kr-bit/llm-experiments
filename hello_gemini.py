import os
from dotenv import load_dotenv
from google import genai

# Load the API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Create the Gemini client
client = genai.Client(api_key=api_key)

# Send a simple message
response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="Explain RAG in one sentence."
)

# Print the response
print(response.text)