import streamlit as st

from gitcontext.answer import answer
from gitcontext.pipeline import ingest

st.title("GitContext")
url = st.text_input("Public GitHub repo URL")

if st.button("Index repository"):
    st.session_state.pop("repo_id", None)
    try:
        with st.spinner("Indexing... large repos take a while"):
            st.session_state.repo_id = ingest(url)
    except Exception as error:
        st.error(f"Indexing failed: {error}")

if "repo_id" in st.session_state:
    st.success(f"Ready: {st.session_state.repo_id}")
    question = st.text_input("Ask a question about the code")
    if st.button("Ask") and question:
        try:
            with st.spinner("Thinking..."):
                text, sources = answer(st.session_state.repo_id, question)
            st.markdown(text)
            with st.expander("Retrieved sources"):
                for s in sources:
                    lines = f":{s['start_line']}-{s['end_line']}" if s["kind"] == "code" else ""
                    st.write(f"{s['path']}{lines}")
        except Exception as error:
            st.error(f"Could not answer: {error}")