# app.py
#
# A simple RAG chatbot.
# Supports both PDF and Word (.docx) documents.
# Asks for the file every run, then answers questions about it.

import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq

load_dotenv()

# Constants
GROQ_API_KEY    = os.getenv("GROQ_API_KEY")
CHUNK_SIZE      = 2000
CHUNK_OVERLAP   = 200
TOP_RESULTS     = 6
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL       = "llama-3.1-8b-instant"
EXIT_WORDS      = ["quit", "exit", "q", "bye"]

# Related search terms for common resume questions.
# When a user asks "company", we also search "work experience employer"
# so the right chunks are found even if the exact word isn't in the resume.
RELATED_QUERIES = [
    "work experience company employer organization",
    "education university college degree",
    "skills tools technologies programming languages",
    "projects built developed created",
    "certifications awards achievements",
]


def ask_document_type():
    """
    Ask the user for document type.
    Accepts any case — pdf, PDF, Pdf all work.
    """
    while True:
        doc_type = input("Document type (pdf / word): ").strip().lower()
        if doc_type in ["pdf", "word"]:
            return doc_type
        print("Please type pdf or word.")


def ask_file_path():
    """
    Ask the user for the full path to their document.
    They can paste the path from anywhere on their computer.
    Automatically removes quotes Windows adds when copying paths.
    """
    while True:
        file_path = input("Full path to your file: ").strip().strip('"').strip("'")
        if os.path.exists(file_path):
            return file_path
        print(f"Could not find the file at: {file_path}")
        print("Tip: Right-click the file → Copy as path → paste here.\n")


def load_document(file_path, doc_type):
    """
    Load the document based on the type the user chose.

    pdf  → PyPDFLoader
    word → Docx2txtLoader
    """
    if doc_type == "pdf":
        loader = PyPDFLoader(file_path)
    else:
        loader = Docx2txtLoader(file_path)

    pages = loader.load()
    print(f"Loaded {len(pages)} pages")
    return pages


def split_pages(pages):
    """
    Split pages into small chunks.

    Larger chunks keep related content together — for example,
    a company name and its job description stay in the same chunk
    instead of being split across two separate chunks.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = splitter.split_documents(pages)
    print(f"Split into {len(chunks)} chunks")
    return chunks


def store_chunks_in_memory(chunks):
    """
    Convert chunks to embeddings and keep them in memory.

    No files are written to disk, so there is nothing to
    delete or clean up between runs.
    """
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    db = Chroma.from_documents(documents=chunks, embedding=embeddings)
    print("Document is ready")
    return db


def find_relevant_chunks(db, question):
    """
    Search the vector database using the user's question AND
    related queries so similar words are also covered.

    Example: user types 'company' — we also search
    'work experience employer organization' to make sure
    the experience section of a resume is always retrieved.

    Duplicates are removed so the same chunk is never sent twice.
    """
    seen_chunks = set()
    all_chunks  = []

    # Search with the user's actual question first
    for chunk in db.similarity_search(question, k=TOP_RESULTS):
        if chunk.page_content not in seen_chunks:
            seen_chunks.add(chunk.page_content)
            all_chunks.append(chunk)

    # Search with related queries to cover similar words
    for related_query in RELATED_QUERIES:
        for chunk in db.similarity_search(related_query, k=3):
            if chunk.page_content not in seen_chunks:
                seen_chunks.add(chunk.page_content)
                all_chunks.append(chunk)

    return all_chunks


def build_prompt(question, chunks):
    """
    Combine the question and retrieved chunks into one prompt.

    The model is told to extract exact details — names, companies,
    skills — instead of giving a vague answer. If it truly cannot
    find the answer, it tells the user what IS in the document.
    """
    context = "\n\n".join(chunk.page_content for chunk in chunks)
    prompt = (
        "You are a helpful assistant. Answer the question based on the context below.\n"
        "Extract exact details like names, companies, dates, and skills from the context.\n"
        "If the specific answer is not found, tell the user what related information is available.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )
    return prompt


def ask(model, db, question):
    """
    Find relevant chunks, send them to the model, print the answer.
    Returns True if successful, False if something went wrong —
    so the main loop stops instead of letting every question fail.
    """
    try:
        chunks   = find_relevant_chunks(db, question)
        prompt   = build_prompt(question, chunks)
        response = model.invoke(prompt)
        print(f"\nAnswer: {response.content}")
        print(f"(Based on {len(chunks)} chunks from the document)\n")
        return True
    except Exception as error:
        print(f"\nSomething went wrong: {error}")
        print("Fix the issue and run the program again. Exiting.\n")
        return False


def main():
    if not GROQ_API_KEY:
        print("GROQ_API_KEY not found. Check your .env file.")
        return

    # Step 1: get the document from the user
    doc_type  = ask_document_type()
    file_path = ask_file_path()

    # Step 2: load, split, and store it in memory
    pages  = load_document(file_path, doc_type)
    chunks = split_pages(pages)
    db     = store_chunks_in_memory(chunks)

    # Step 3: connect to the model and start the chat
    model = ChatGroq(api_key=GROQ_API_KEY, model=LLM_MODEL, temperature=0)

    print("\nWhat details do you want? Type 'quit' to exit.\n")
    while True:
        question = input("You: ").strip()
        if question.lower() in EXIT_WORDS:
            print("Goodbye!")
            break
        if question:
            success = ask(model, db, question)
            if not success:
                break


if __name__ == "__main__":
    main()