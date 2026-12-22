import streamlit as st

from rag import ask_rag
from pdf_reader import get_subjects
from vector_store import STORE_DIR, build_index

st.set_page_config(
    page_title="ExamPilot",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 ExamPilot")
st.caption("Your personal AI university assistant")

# Sidebar
st.sidebar.title("📚 My Subjects")

subjects = get_subjects()

if not subjects:
    st.warning("No subjects found.")
    st.stop()

subject = st.sidebar.selectbox(
    "Select a subject",
    subjects
)

if st.sidebar.button("🔄 Index documents"):
    with st.spinner("Processing documents..."):
        build_index(subject)
    st.rerun()

if not (STORE_DIR / f"{subject}.npz").exists():
    st.info("Index this subject before asking questions.")
    st.stop()

# Separate chat history per subject
if "chats" not in st.session_state:
    st.session_state.chats = {}

if subject not in st.session_state.chats:
    st.session_state.chats[subject] = []

messages = st.session_state.chats[subject]

if st.sidebar.button("🗑️ Clear chat"):
    messages.clear()
    st.rerun()


def display_sources(sources):
    with st.expander("📖 Retrieved sources"):
        for source in sources:
            st.write(
                f"**{source['filename']}** — "
                f"Page {source['page']}"
            )
            st.caption(
                f"Similarity: {source['score']:.4f}"
            )
            st.text(source["text"])
            st.divider()


# Display previous messages
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if "sources" in message:
            display_sources(message["sources"])


# Chat input
if question := st.chat_input(f"Ask about {subject}..."):

    with st.chat_message("user"):
        st.write(question)

    messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("assistant"):
        with st.spinner("Searching your lectures..."):
            answer, sources = ask_rag(question, subject)

        st.markdown(answer)
        display_sources(sources)

    messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
