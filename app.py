import streamlit as st

import config
from llm import ask_llm
from rag import Retriever

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel.")


@st.cache_resource(show_spinner="Loading documents...")
def load_retriever():
    return Retriever()


def source_line(chunks):
    if not chunks:
        return "Source: none"
    names = sorted({f"{c['source']} (page {c['page']})" for c in chunks})
    return "Source: " + ", ".join(names)


try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("The app is not configured: GROQ_API_KEY is missing from Secrets.")
    st.stop()

retriever = load_retriever()

if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message("user"):
        st.write(item["question"])
    with st.chat_message("assistant"):
        st.markdown(item["answer"])
        st.caption(item["source"])

question = st.chat_input("Type your question", max_chars=config.MAX_QUESTION_CHARS)

if question:
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching..."):
                found = retriever.search(question)
                if found:
                    answer, used = ask_llm(api_key, question, found)
                else:
                    answer, used = config.NOT_FOUND, []
        except Exception as error:
            print("Error:", error)  # visible only in the app logs
            st.error("Something went wrong. Please try again in a minute.")
        else:
            source = source_line(used)
            st.markdown(answer)
            st.caption(source)
            st.session_state.history.append(
                {"question": question, "answer": answer, "source": source}
            )
