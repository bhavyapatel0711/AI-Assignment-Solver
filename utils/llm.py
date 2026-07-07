import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Retrieve the Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Ensure the API key is present
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Please ensure it is set in your .env file "
        "or exported as an environment variable."
    )

# Initialize the ChatGroq LLM instance
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    temperature=0.0,
)

__all__ = ["llm"]