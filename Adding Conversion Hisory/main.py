from hf import generate_response
import io
import streamlit as st

CSS = """
<style>
.history-wrap {max-height: 300px; overflow-y: auto; border: 1px solid #ccc; padding: 10px; margin-bottom: 10px;}
.qa-card {
    border: 1px solid #ccc;
    padding: 10px;
    margin-bottom: 10px;
    border-radius: 5px;
}
.q{font-weight: bold; color: #333;}
.a{margin-top: 5px; color: #555;}
</style>
"""

def export_history(history):
    text = "".join([f"Q: {q}\nA: {a}\n\n" for q, a in history])
    return io.BytesIO(text.encode("utf-8"))

def setup_ui():
    st.set_page_config(page_title="Chat with History", layout="wide")
    st.title("Chat with History")
    st.write("This app allows you to chat with a model and keeps a history of your conversations. You can export the history as a text file.")
    st.session_state.setdefault("history", [])
    col_clear, col_export = st.columns([1, 1])
    with col_clear:
        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()
    with col_export:
        if st.session_state.history:
            st.download_button(
                label="Export History",
                data=export_history(st.session_state.history),
                file_name="chat_history.txt",
                mime="text/plain"
            )
    user_input = st.text_area("Your Question:", height=100)
    if st.button("ask"):
        if user_input.strip():
            q = user_input.strip()
            if q:
                with st.spinner("Generating response..."):
                    a = generate_response(q)
                st.session_state.history.append((q, a))
                st.rerun()
            else:
                st.warning("Please enter a question before asking.")
    st.markdown(CSS, unsafe_allow_html=True)

    cards = []
    for i, h in enumerate(reversed(st.session_state.history)):
        q, a = h
        card_html = f"""
        <div class="qa-card">
            <div class="q">Q: {q}</div>
            <div class="a">A: {a}</div>
        </div>
        """
        cards.append(card_html)
def main():
    setup_ui()

if __name__ == "__main__":
    main()