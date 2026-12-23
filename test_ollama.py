from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.2")

response = model.invoke(
    "What is Generative AI?"
)

print(response.content)