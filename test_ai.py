import os

from dotenv import load_dotenv
from openai import OpenAI


# Load the API key from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


# Create the OpenAI client
client = OpenAI(
    api_key=api_key
)


# Send a simple test request
response = client.responses.create(
    model="gpt-5.6-luna",
    input="""
You are CodeFixer.

Fix this broken Python code and briefly explain the problem:

def hello(name)
    print("Hello " + name)
"""
)


print("AI RESPONSE:")
print(response.output_text)