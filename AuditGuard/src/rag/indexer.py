import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma
from langchain_core.embeddings import FakeEmbeddings # <--- CHANGED
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

DB_PATH = "src/rag/chroma_db"

def build_index():
    print("Indexing Policy Documents (MOCK MODE)...")
    if not os.path.exists("data/aml_policy.pdf"):
        print("Error: PDF not found.")
        return

    loader = PyPDFLoader("data/aml_policy.pdf")
    docs = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)

    # Use Fake Embeddings (size 1536 matches OpenAI's shape)
    embeddings = FakeEmbeddings(size=1536)

    Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=DB_PATH
    )
    print(f"Index built at {DB_PATH}")

if __name__ == "__main__":
    build_index()