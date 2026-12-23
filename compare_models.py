
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(temperature=0.3):

    provider = os.getenv("LLM_PROVIDER", "groq")

    if provider == "groq":

        llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=temperature
        )

    elif provider == "ollama":

        llm = ChatOllama(
            model="llama3.2",
            temperature=temperature
        )

    else:
        raise ValueError("Invalid LLM_PROVIDER")

    return llm
