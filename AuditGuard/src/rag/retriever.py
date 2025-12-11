from langchain_chroma import Chroma
from langchain_core.embeddings import FakeEmbeddings # <--- CHANGED

DB_PATH = "src/rag/chroma_db"

def get_retriever():
    # Must use same embedding size as indexer
    embeddings = FakeEmbeddings(size=1536)
    
    vector_db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )
    return vector_db.as_retriever(search_kwargs={"k": 2})