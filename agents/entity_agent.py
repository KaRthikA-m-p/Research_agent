from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

def extract_entities(text):
    response = llm.invoke(
        f"""
        Extract:
        - People
        - Organizations
        - Technologies
        - Topics

        Return JSON.

        {text[:5000]}
        """
    )
    return response.content