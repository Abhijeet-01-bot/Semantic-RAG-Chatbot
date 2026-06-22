import google.generativeai as genai
import os

from pipeline.retriever import retrieve

# ✅ Load API key from environment
api_key = os.getenv("GOOGLE_API_KEY")

# ✅ Configure Gemini
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-3.1-flash-lite")


def ask(query):

    docs = retrieve(query, k=15)

    context = "\n\n".join([
        f"[Source: {d.metadata['source_file']} | Page: {d.metadata['page']}]\n{d.page_content}"
        for d in docs
    ])

    prompt = f"""
You are a highly accurate AI assistant.

Rules:
1. Answer ONLY from the context
2. Do NOT guess
3. If not found, say "Not found in documents"
4. Extract exact values for numbers/tables

Context:
{context}

Question:
{query}
"""

    response = model.generate_content(prompt)

    return response.text, docs