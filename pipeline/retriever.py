from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings

from utils.embeddings import embed_texts, embed_query


# ✅ Same CustomEmbedding class as ingest.py
class CustomEmbeddings(Embeddings):

    def embed_documents(self, texts):
        return embed_texts(texts)

    def embed_query(self, text):
        return embed_query(text)


def get_retriever():

    db = FAISS.load_local(
        "vectorstore",
        embeddings=CustomEmbeddings(),   # ✅ FIX HERE
        allow_dangerous_deserialization=True
    )

    return db


def retrieve(query, k=15):

    db = get_retriever()

    docs = db.similarity_search(query, k=k)

    return docs