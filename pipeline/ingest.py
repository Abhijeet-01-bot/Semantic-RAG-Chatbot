import json
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from utils.chunking import chunk_blocks
from utils.embeddings import embed_texts, embed_query


class CustomEmbeddings(Embeddings):
    """
    Wrap SentenceTransformer for LangChain compatibility
    """

    def embed_documents(self, texts):
        return embed_texts(texts)

    def embed_query(self, text):
        return embed_query(text)


def create_vectorstore():

    # ✅ Load data
    with open("extracted_data/final_knowledge_blocks.json", "r", encoding="utf-8") as f:
        blocks = json.load(f)

    print("Chunking data...")
    chunks = chunk_blocks(blocks)

    documents = [
        Document(
            page_content=c["text"],
            metadata=c["metadata"]
        )
        for c in chunks
    ]

    print("Creating embeddings + FAISS index...")
    
    db = FAISS.from_documents(
        documents,
        embedding=CustomEmbeddings()
    )

    db.save_local("vectorstore")

    print(f"✅ Vectorstore created with {len(documents)} chunks")


if __name__ == "__main__":
    create_vectorstore()