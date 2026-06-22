from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

def summarize(text):
    response = llm.invoke(
        f"Summarize the following document:\n\n{text[:5000]}"
    )
    return response.content