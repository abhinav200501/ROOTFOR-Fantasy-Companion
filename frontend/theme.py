import streamlit as st

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,560;9..144,680&family=Outfit:wght@380;500;640&display=swap');

html, body, [class*="css"] {
  font-family: "Outfit", "Segoe UI", sans-serif;
}
.stApp {
  background:
    radial-gradient(900px 420px at 8% -10%, rgba(61, 220, 151, 0.16), transparent 55%),
    radial-gradient(700px 380px at 100% 0%, rgba(232, 184, 74, 0.12), transparent 50%),
    #09111c;
  color: #f6f1e7;
}
.block-container {
  max-width: 1180px;
  padding-top: 1.4rem;
  padding-bottom: 3.2rem;
}
header[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
h1, h2, h3, .rf-display {
  font-family: "Fraunces", Georgia, serif;
  letter-spacing: -0.03em;
}
div[data-testid="stMarkdownContainer"] p { margin-bottom: 0.35rem; }

.rf-hero {
  display: grid;
  grid-template-columns: 1.4fr 0.8fr;
  gap: 1.25rem;
  align-items: stretch;
  padding: 1.35rem 1.4rem 1.25rem;
  border-radius: 28px;
  background:
    linear-gradient(135deg, rgba(255,255,255,0.04), transparent 42%),
    linear-gradient(160deg, #142033 0%, #0d1728 70%);
  border: 1px solid rgba(246, 241, 231, 0.1);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.28);
  margin-bottom: 0.85rem;
}
.rf-eyebrow {
  margin: 0 0 0.35rem;
  color: #3ddc97;
  font-size: 0.74rem;
  font-weight: 640;
  letter-spacing: 0.18em;
  text-transform: uppercase;
}
.rf-hero h1 {
  margin: 0;
  font-size: 4.1rem;
  line-height: 0.9;
  font-weight: 680;
  color: #f6f1e7;
}
.rf-lede {
  max-width: 38rem;
  margin: 0.7rem 0 0;
  color: #c9d0dc;
  font-size: 1.05rem;
  line-height: 1.45;
}
.rf-now {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 1rem 1.05rem;
  border-radius: 20px;
  background: rgba(6, 12, 22, 0.55);
  border: 1px solid rgba(232, 184, 74, 0.28);
}
.rf-now span {
  color: #e8b84a;
  font-size: 0.72rem;
  font-weight: 640;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}
.rf-now strong {
  display: block;
  margin-top: 0.35rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 2.4rem;
  font-weight: 680;
  line-height: 1;
}
.rf-now p {
  margin: 0.55rem 0 0;
  color: #f6f1e7;
  font-size: 1rem;
}
.rf-now em {
  margin-top: 0.8rem;
  color: #9aa6bb;
  font-style: normal;
  font-size: 0.82rem;
}
.rf-note {
  color: #8f9bb0;
  font-size: 0.82rem;
  margin: 0.15rem 0 0.9rem;
}

.rf-metrics {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.75rem;
  margin: 0.2rem 0 1.15rem;
}
.rf-metric {
  padding: 0.95rem 1rem 0.85rem;
  border-radius: 18px;
  background: rgba(18, 27, 43, 0.92);
  border: 1px solid rgba(246, 241, 231, 0.08);
}
.rf-metric span {
  display: block;
  color: #9aa6bb;
  font-size: 0.78rem;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.rf-metric strong {
  display: block;
  margin-top: 0.25rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 2rem;
  font-weight: 680;
  line-height: 1.05;
}
.rf-section-label {
  margin: 0.2rem 0 0.55rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 1.55rem;
  font-weight: 560;
}

.rf-signal {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 1rem;
  padding: 1.1rem 1.15rem;
  border-radius: 22px;
  margin-bottom: 1rem;
  border: 1px solid rgba(246, 241, 231, 0.08);
  background: #121b2b;
}
.rf-good { box-shadow: inset 4px 0 0 #3ddc97; }
.rf-bad { box-shadow: inset 4px 0 0 #ff6d6d; }
.rf-neutral { box-shadow: inset 4px 0 0 #8f9bb0; }
.rf-pill {
  display: inline-block;
  padding: 0.22rem 0.6rem;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 640;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}
.rf-good .rf-pill { background: rgba(61, 220, 151, 0.16); color: #7ef0be; }
.rf-bad .rf-pill { background: rgba(255, 109, 109, 0.16); color: #ffb4b4; }
.rf-neutral .rf-pill { background: rgba(143, 155, 176, 0.16); color: #d5dbe6; }
.rf-signal h3 {
  margin: 0.45rem 0 0.2rem;
  font-size: 2.15rem;
  line-height: 1;
}
.rf-copy { margin: 0; color: #c9d0dc; max-width: 36rem; }
.rf-stats { display: grid; gap: 0.55rem; }
.rf-stat {
  padding: 0.55rem 0.7rem;
  border-radius: 14px;
  background: rgba(9, 17, 28, 0.55);
}
.rf-stat small {
  display: block;
  color: #9aa6bb;
  font-size: 0.72rem;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.rf-stat b {
  font-family: "Fraunces", Georgia, serif;
  font-size: 1.25rem;
}
.rf-bar {
  height: 6px;
  margin-top: 0.45rem;
  border-radius: 999px;
  background: rgba(246, 241, 231, 0.08);
  overflow: hidden;
}
.rf-bar i {
  display: block;
  height: 100%;
  border-radius: inherit;
  background: linear-gradient(90deg, #e8b84a, #3ddc97);
}

.rf-panel-title {
  margin: 0 0 0.65rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 1.45rem;
}
.rf-feed { display: flex; flex-direction: column; gap: 0.5rem; }
.rf-ball {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 0.75rem;
  align-items: start;
  padding: 0.7rem 0.8rem;
  border-radius: 16px;
  background: rgba(18, 27, 43, 0.75);
  border: 1px solid rgba(246, 241, 231, 0.06);
}
.rf-ball.rf-live {
  border-color: rgba(61, 220, 151, 0.45);
  background: rgba(61, 220, 151, 0.08);
}
.rf-over {
  min-width: 2.6rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 1.15rem;
  color: #e8b84a;
}
.rf-ball p { margin: 0; color: #f6f1e7; }
.rf-ball small { color: #9aa6bb; }

.rf-split { display: grid; grid-template-columns: 1fr 1fr; gap: 0.6rem; margin-bottom: 0.8rem; }
.rf-heart, .rf-wallet {
  padding: 0.85rem 0.85rem 0.75rem;
  border-radius: 16px;
  min-height: 7.2rem;
}
.rf-heart { background: rgba(255, 109, 109, 0.1); border: 1px solid rgba(255, 109, 109, 0.22); }
.rf-wallet { background: rgba(61, 220, 151, 0.1); border: 1px solid rgba(61, 220, 151, 0.22); }
.rf-wallet.rf-off { background: rgba(232, 184, 74, 0.1); border-color: rgba(232, 184, 74, 0.28); }
.rf-heart span, .rf-wallet span {
  display: block;
  font-size: 0.72rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #c9d0dc;
}
.rf-heart strong, .rf-wallet strong {
  display: block;
  margin-top: 0.35rem;
  font-family: "Fraunces", Georgia, serif;
  font-size: 1.25rem;
  line-height: 1.15;
}
.rf-heart p, .rf-wallet p { margin: 0.4rem 0 0; color: #c9d0dc; font-size: 0.88rem; }

.rf-xi { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.35rem; }
.rf-chip {
  padding: 0.32rem 0.65rem;
  border-radius: 999px;
  background: rgba(246, 241, 231, 0.06);
  border: 1px solid rgba(246, 241, 231, 0.08);
  font-size: 0.88rem;
}
.rf-chip b {
  margin-left: 0.3rem;
  color: #e8b84a;
  font-size: 0.68rem;
  letter-spacing: 0.08em;
}
.rf-table { width: 100%; border-collapse: collapse; margin-top: 0.2rem; }
.rf-table th {
  text-align: left;
  color: #9aa6bb;
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-weight: 500;
  padding: 0.35rem 0.4rem 0.55rem;
}
.rf-table td {
  padding: 0.48rem 0.4rem;
  border-top: 1px solid rgba(246, 241, 231, 0.06);
}
.rf-table .rf-you td {
  color: #7ef0be;
  background: rgba(61, 220, 151, 0.08);
}
.rf-answer {
  margin-top: 0.7rem;
  padding: 0.85rem 0.95rem;
  border-radius: 16px;
  background: rgba(61, 220, 151, 0.08);
  border: 1px solid rgba(61, 220, 151, 0.22);
  color: #f6f1e7;
  line-height: 1.45;
}

section[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #10192b 0%, #0b1322 100%);
  border-right: 1px solid rgba(246, 241, 231, 0.06);
}
section[data-testid="stSidebar"] .stButton button,
.stButton button {
  border-radius: 999px;
  border: 1px solid rgba(246, 241, 231, 0.14);
  font-weight: 500;
}
div[data-testid="stTextInput"] input {
  border-radius: 14px;
  background: rgba(9, 17, 28, 0.65);
  border-color: rgba(246, 241, 231, 0.12);
}
div[data-testid="stExpander"] {
  border-radius: 16px;
  border-color: rgba(246, 241, 231, 0.08);
  background: rgba(18, 27, 43, 0.55);
}

@media (max-width: 860px) {
  .rf-hero, .rf-signal, .rf-metrics, .rf-split { grid-template-columns: 1fr; }
  .rf-hero h1 { font-size: 3rem; }
}
</style>
"""


def inject_theme():
    st.markdown(THEME_CSS, unsafe_allow_html=True)
