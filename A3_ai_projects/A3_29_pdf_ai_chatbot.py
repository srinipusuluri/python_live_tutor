r"""Python Zero-to-Practice | A3 AI projects | Lesson 29: 29. PDF AI Chatbot

Chat with your own PDF files in a web interface made with Streamlit, with
source references shown under each answer.

Run:  python A3_29_pdf_ai_chatbot.py

Expected output:
    A browser tab opens at http://localhost:8501 with an upload box, a chat input and a source caption under each answer.
"""

# pip install streamlit langchain langchain-community langchain-openai langchain-text-splitters faiss-cpu pypdf
# Save as app.py and run: streamlit run app.py
# Streamlit turns a Python script into a web app
import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

# Page title and upload button
st.title("📄 Chat with your PDF")
uploaded = st.file_uploader("Upload a PDF", type="pdf")

# Build the search index once, then remember it between clicks
if uploaded and "store" not in st.session_state:
    reader = PdfReader(uploaded)
    texts, metas = [], []
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    # Cut each page into pieces and record the page number
    for number, page in enumerate(reader.pages, start=1):
        for piece in splitter.split_text(page.extract_text() or ""):
            texts.append(piece)
            metas.append({"page": number})
    # Store the pieces so they can be searched by meaning
    st.session_state.store = FAISS.from_texts(texts, OpenAIEmbeddings(), metadatas=metas)

# The chat box at the bottom of the page
question = st.chat_input("Ask something about the PDF")
# Find matching pieces and ask the model to answer
if question and "store" in st.session_state:
    docs = st.session_state.store.similarity_search(question, k=3)
    context = "\n\n".join(d.page_content for d in docs)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    answer = llm.invoke(f"Answer using only this context:\n{context}\n\nQuestion: {question}").content
    # Show the question, the answer and the page numbers
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        st.write(answer)
        st.caption("Sources: pages " + ", ".join(str(p) for p in sorted({d.metadata['page'] for d in docs})))
