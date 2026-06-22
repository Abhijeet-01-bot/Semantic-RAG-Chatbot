from sentence_transformers import SentenceTransformer

# ✅ Use YOUR exact path
MODEL_PATH = "D:/Rag_chatbot/models"

# ✅ Load model locally
model = SentenceTransformer(MODEL_PATH)


def embed_texts(texts):
    return model.encode(texts, show_progress_bar=True)


def embed_query(query):
    return model.encode([query])[0]