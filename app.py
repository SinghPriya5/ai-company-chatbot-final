import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import CSVLoader, PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FastEmbedEmbeddings  # 🔥 FAST

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

st.title("🤖 AI Company Chatbot")

uploaded_file = st.file_uploader("Upload file", type=["csv", "pdf"])

@st.cache_resource(show_spinner=False)
def create_vectorstore(file_path):
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    else:
        loader = CSVLoader(file_path)

    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,   # 🔥 optimized
        chunk_overlap=20
    )
    chunks = splitter.split_documents(docs)

    embeddings = FastEmbedEmbeddings()  # 🚀 5x faster

    return FAISS.from_documents(chunks, embeddings)


if uploaded_file:
    file_path = uploaded_file.name
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    vectorstore = create_vectorstore(file_path)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 1})  # 🔥 faster

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = ChatPromptTemplate.from_template(
        "Answer only from the given context.\n\nContext:\n{context}\n\nQuestion: {question}"
    )

    query = st.text_input("Ask your question:")

    if query:
        with st.spinner("⚡ Generating answer..."):

            docs = retriever.invoke(query)

            context = "\n".join([doc.page_content[:100] for doc in docs])

            chain = prompt | llm | StrOutputParser()

            response = chain.invoke({
                "context": context,
                "question": query
            })

        st.success("Answer:")
        st.write(response)