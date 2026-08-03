from langchain_ollama import ChatOllama

def get_llm(model_name: str = "llama3.2:3b"):
    return ChatOllama(model=model_name)