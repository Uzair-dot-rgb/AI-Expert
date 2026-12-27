def run_snap_and_explain():
    st.title("📸 Snap & Explain")
    st.session_state.setdefault("history_se", [])
    c1, c2 = st.columns([1, 2])
    if c1.button("🧹 Clear", key = "c_se"): st.session_state.history_se = []; st.rerurn()
    if st.session_state.history_se:
        c2.download_button("📄 Export", export_txt(st.session_state.history_se), "Snap_and_Explain_Answers.txt", "text/plain")
    with st.form("se_form"):
        photo = st.file_uploader("Upload a photo (homework, diagram or object):", type = ["png", "jpg", "jpeg"])
        q = st.text_area("Your question:", height = 100, placeholder = "Example: Solve this step by step.")
        go = st.form_submit_button("Explain")
    if go:
        if photo is None: st.warning("⚠️ Upload a photo first.")
        elif not q.strip(): st.warning("⚠️ Type a question about your photo.")
        else:
            ok, reason = is_safe(q.strip())
            if not ok:
                st.error(f"⚠️ Qestion is blocked by the safety check ({reason}). Ask about a homework, a diagram, or an object.")
            else:
                with st.spinner("Looking at your photo..."):
                    ans, err = explain_image(photo.getvalue(), q.strip())
                if err: st.error(err)
                else:
                    st.session_state.history_se.insert(0, {"question":q.strip(), "answer":ans, "photo":photo.getvalue()})
                    st.rerun
    if not st.session_state.history_se: return
    st.image(st.session_state.history_se[0]["photo"], caption = "Latest photo", width = 300)
    st.markdown(CHAT_CSS, unsafe_allow_html = True)
    html = '<div class = "wrap">'
    for i, q in enumerate(st.session_state.history_se, 1):
        html += f'<div class = "card"><div class = "q">Q{i}: {qa["question"]}</div><div class = "a">{qa["answer"]}</div></div>'
    st.markdown(html + "</div>", unsafe_allow_html = True)