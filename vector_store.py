import os
import pickle
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

VECTOR_STORE_PATH = "vector_store.pkl"


def create_vector_store(chunks: list):
    """Create a FAISS vector store from text chunks."""
    embeddings = OpenAIEmbeddings(
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    vector_store = FAISS.from_texts(texts=chunks, embedding=embeddings)

    with open(VECTOR_STORE_PATH, "wb") as f:
        pickle.dump(vector_store, f)

    return vector_store


def load_vector_store():
    """Load an existing FAISS vector store from disk."""
    if os.path.exists(VECTOR_STORE_PATH):
        with open(VECTOR_STORE_PATH, "rb") as f:
            return pickle.load(f)
    return None
