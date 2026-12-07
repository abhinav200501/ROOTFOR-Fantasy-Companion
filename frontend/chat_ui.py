import html
import streamlit as st
from ai.explainer import answer_question


def render_chat(event, impacts, rank, points):
    st.markdown('<p class="rf-panel-title">Ask ROOTFOR</p>', unsafe_allow_html=True)
    question = st.text_input(
        "Question",
        key="rootfor_question",
        placeholder="Why did this event help or hurt me?",
        label_visibility="collapsed",
    )
    if st.button("Explain this ball", key="rootfor_explain", type="primary"):
        st.session_state.rootfor_answer = answer_question(question, event, impacts, rank, points)
    answer = st.session_state.get("rootfor_answer")
    if answer:
        safe = html.escape(answer).replace("\n", "<br>")
        st.markdown(f'<div class="rf-answer">{safe}</div>', unsafe_allow_html=True)
