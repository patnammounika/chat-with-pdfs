import streamlit as st
from dotenv import load_dotenv
from pdf_processor import extract_text_from_pdfs, split_into_chunks
from vector_store import create_vector_store, load_vector_store
from chat_engine import get_answer

load_dotenv()

st.set_page_config(
    page_title="Chat with Multiple PDFs",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
    <style>
        .main-title { font-size: 2rem; font-weight: 700; color: #1A56A0; }
        .sub-title { font-size: 1rem; color: #666; margin-bottom: 1rem; }
        .chat-user { background: #e8f0fe; border-radius: 10px;
                     padding: 10px 15px; margin: 6px 0; text-align: right; }
        .chat-bot { background: #f1f3f4; border-radius: 10px;
                    padding: 10px 15px; margin: 6px 0; text-align: left; }
        .source-box { background: #fff8e1; border-left: 4px solid #f9a825;
                      padding: 8px 12px; border-radius: 4px;
                      font-size: 0.85rem; color: #555; margin-top: 4px; }
        .status-box { background: #e8f5e9; border-radius: 8px;
                      padding: 10px 15px; color: #2e7d32; font-weight: 500; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">📚 Chat with Multiple PDFs</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Upload multiple PDF files and ask questions across all of them instantly.</div>', unsafe_allow_html=True)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "pdf_names" not in st.session_state:
    st.session_state.pdf_names = []

with st.sidebar:
    st.header("📂 Upload Your PDFs")
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
        for f in uploaded_files:
            st.markdown(f"- 📄 {f.name}")

    st.markdown("---")

    if st.button("⚡ Process PDFs", use_container_width=True, type="primary"):
        if not uploaded_files:
            st.error("Please upload at least one PDF first!")
        else:
            with st.spinner("Reading PDFs..."):
                raw_text = extract_text_from_pdfs(uploaded_files)

            with st.spinner("Splitting into chunks..."):
                chunks = split_into_chunks(raw_text)

            with st.spinner("Creating knowledge base..."):
                st.session_state.vector_store = create_vector_store(chunks)
                st.session_state.pdf_names = [f.name for f in uploaded_files]
                st.session_state.chat_history = []

            st.markdown('<div class="status-box">✅ Knowledge base ready! Start chatting below.</div>', unsafe_allow_html=True)

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")
    st.markdown("**How it works:**")
    st.markdown("1. Upload your PDFs")
    st.markdown("2. Click Process PDFs")
    st.markdown("3. Ask any question!")
    st.markdown("---")
    st.markdown("**Powered by:** OpenAI + FAISS + LangChain")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Chat")

    if st.session_state.vector_store is None:
        st.info("👈 Upload your PDFs from the sidebar and click **Process PDFs** to start chatting.")
    else:
        st.markdown(f'<div class="status-box">📚 Knowledge base loaded from: {", ".join(st.session_state.pdf_names)}</div>', unsafe_allow_html=True)
        st.markdown("")

        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f'<div class="chat-user">🧑 {message["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-bot">🤖 {message["content"]}</div>', unsafe_allow_html=True)
                if message.get("sources"):
                    with st.expander("📌 View Sources"):
                        for src in message["sources"]:
                            st.markdown(f'<div class="source-box">{src}</div>', unsafe_allow_html=True)

        user_question = st.chat_input("Ask anything from your PDFs...")

        if user_question:
            st.session_state.chat_history.append({
                "role": "user",
                "content": user_question
            })

            with st.spinner("Thinking..."):
                result = get_answer(user_question, st.session_state.vector_store)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result.get("sources", [])
            })

            st.rerun()

with col2:
    st.subheader("💡 Sample Questions")
    sample_questions = [
        "What is the main topic of these documents?",
        "Summarize all the documents in 5 points",
        "What are the key findings?",
        "Compare information across documents",
        "What conclusions are mentioned?",
    ]

    for q in sample_questions:
        if st.button(q, use_container_width=True):
            if st.session_state.vector_store:
                st.session_state.chat_history.append({"role": "user", "content": q})
                result = get_answer(q, st.session_state.vector_store)
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result.get("sources", [])
                })
                st.rerun()
            else:
                st.warning("Please process your PDFs first!")

    st.markdown("---")
    st.subheader("📊 Stats")
    if st.session_state.vector_store:
        st.metric("PDFs Loaded", len(st.session_state.pdf_names))
        st.metric("Questions Asked", len([m for m in st.session_state.chat_history if m["role"] == "user"]))
    else:
        st.metric("PDFs Loaded", 0)
        st.metric("Questions Asked", 0)
