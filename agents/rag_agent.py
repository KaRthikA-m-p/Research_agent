from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

def answer_question(vectordb, question):

    docs = vectordb.similarity_search(question, k=5)

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    response = llm.invoke(
        f"""
        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    return response.content