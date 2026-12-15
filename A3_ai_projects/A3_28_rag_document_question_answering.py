r"""Python Zero-to-Practice | A3 AI projects | Lesson 28: 28. RAG Document Question-Answering

Upload a PDF, split the text, create embeddings, retrieve the most relevant
chunks and let an LLM answer from them (Retrieval-Augmented Generation).

Run:  python A3_28_rag_document_question_answering.py

Expected output:
    Example output:
    The document concludes that early testing reduces project cost.
    Sources: pages [4, 7]
"""

# pip install langchain langchain-community langchain-openai langchain-text-splitters faiss-cpu pypdf
# RAG: find the relevant parts of a document, then answer from them
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

pages = PyPDFLoader("document.pdf").load()                              # 1. load
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
chunks = splitter.split_documents(pages)                                # 2. split
store = FAISS.from_documents(chunks, OpenAIEmbeddings())                # 3. embed + store
retriever = store.as_retriever(search_kwargs={"k": 3})                  # 4. retrieve top 3

# The model that writes the answer
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Answer one question from the document
def ask(question):
    # Find the most relevant pieces
    docs = retriever.invoke(question)
    # Join them into one block of text
    context = "\n\n".join(doc.page_content for doc in docs)
    # Ask the model to answer from that text only
    answer = llm.invoke(f"Use only this context to answer.\n\nContext:\n{context}\n\nQuestion: {question}")
    # Note which pages were used (page numbers start at 0, so add 1)
    pages_used = sorted({doc.metadata.get("page", 0) + 1 for doc in docs})
    return answer.content, pages_used

# Ask a question and show the sources
answer, pages_used = ask("What is the main conclusion of the document?")
print(answer)
print("Sources: pages", pages_used)
