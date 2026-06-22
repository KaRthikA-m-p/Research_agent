from langchain_community.vectorstores import Chroma

from ingestion.embedder import get_embedding_model

def create_vectordb(chunks):

    embeddings = get_embedding_model()

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./vectordb"
    )

    vectordb.persist()

    return vectordb