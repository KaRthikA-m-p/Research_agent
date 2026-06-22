import streamlit as st

from ingestion.loader import load_pdf
from ingestion.chunker import chunk_documents

from vectordb.chroma_store import create_vectordb

from agents.summary_agent import summarize
from agents.entity_agent import extract_entities
from agents.rag_agent import answer_question

st.title(
    "ResearchPilot AI"
)

uploaded = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if uploaded:

    with open(
        f"data/{uploaded.name}",
        "wb"
    ) as f:

        f.write(uploaded.getbuffer())

    docs = load_pdf(
        f"data/{uploaded.name}"
    )

    chunks = chunk_documents(
        docs
    )

    vectordb = create_vectordb(
        chunks
    )

    text = "\n".join(
        [
            x.page_content
            for x in docs
        ]
    )

    summary = summarize(text)

    entities = extract_entities(text)

    st.subheader("Summary")

    st.write(summary)

    st.subheader("Entities")

    st.write(entities)

    question = st.text_input(
        "Ask question"
    )

    if question:

        answer = answer_question(
            vectordb,
            question
        )

        st.write(answer)