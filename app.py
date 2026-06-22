import os
import shutil
import warnings
import streamlit as st

# ✅ Hide FutureWarning from google.generativeai
warnings.filterwarnings("ignore", category=FutureWarning)

# ✅ Reduce Streamlit + transformers watcher issues
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"

st.set_page_config(
    page_title="Semantic RAG Chatbot",
    layout="wide"
)

st.title("📄 Semantic RAG Chatbot")

st.sidebar.header("Project Controls")


def check_required_files():
    status = {}

    status["raw_text_blocks"] = os.path.exists("extracted_data/raw_text_blocks.json")
    status["final_knowledge_blocks"] = os.path.exists("extracted_data/final_knowledge_blocks.json")
    status["vectorstore"] = os.path.exists("vectorstore")

    return status


def rebuild_pipeline():
    """
    Lazy import heavy modules only when rebuild button is clicked.
    This prevents Streamlit startup crash.
    """
    from utils.pdf_text_extractor import extract_pdf_text
    from utils.block_builder import build_blocks
    from pipeline.ingest import create_vectorstore

    if os.path.exists("vectorstore"):
        shutil.rmtree("vectorstore")

    extract_pdf_text()
    build_blocks()
    create_vectorstore()


def ask_backend(query):
    """
    Lazy import chatbot only when user asks a question.
    """
    from pipeline.chatbot import ask
    return ask(query)


# ✅ Sidebar status
status = check_required_files()

st.sidebar.subheader("System Status")

st.sidebar.write(f"Raw extraction: {'✅' if status['raw_text_blocks'] else '❌'}")
st.sidebar.write(f"Knowledge blocks: {'✅' if status['final_knowledge_blocks'] else '❌'}")
st.sidebar.write(f"Vectorstore: {'✅' if status['vectorstore'] else '❌'}")


# ✅ Rebuild button
if st.sidebar.button("🔁 Rebuild Pipeline"):
    with st.spinner("Rebuilding extraction, blocks, and vectorstore..."):
        try:
            rebuild_pipeline()
            st.sidebar.success("✅ Rebuild completed successfully.")
            st.rerun()
        except Exception as e:
            st.sidebar.error("❌ Rebuild failed")
            st.exception(e)


# ✅ Main chatbot area
query = st.chat_input("Ask a question from your PDFs...")

if query:
    st.chat_message("user").write(query)

    with st.spinner("Searching documents and generating answer..."):
        try:
            answer, docs = ask_backend(query)

            st.chat_message("assistant").write(answer)

            with st.expander("📚 Retrieved Sources"):
                if not docs:
                    st.warning("No documents retrieved.")
                else:
                    for i, d in enumerate(docs, start=1):
                        source = d.metadata.get("source_file", "Unknown")
                        page = d.metadata.get("page", "Unknown")

                        st.markdown(f"**Source {i}: {source} | Page {page}**")
                        st.write(d.page_content[:800])

        except Exception as e:
            st.error("❌ Backend error occurred")
            st.exception(e)