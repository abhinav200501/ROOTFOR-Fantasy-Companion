import html
import streamlit as st


def render_heart_vs_wallet(event, my_team):
    player = event["player"]
    selected = player in my_team["players"]
    wallet_class = "rf-wallet" if selected else "rf-wallet rf-off"
    if selected:
        wallet_title = "Scores for you"
        wallet_copy = f"{player} is in your XI, so this event can move your points."
    else:
        wallet_title = "No direct score"
        wallet_copy = f"{player} is outside your XI, so this event does not add your points."
    st.markdown(
        f"""
        <p class="rf-panel-title">Heart vs wallet</p>
        <div class="rf-split">
          <div class="rf-heart">
            <span>Heart</span>
            <strong>India</strong>
            <p>Favourite side for this demo. A fan lean, not a prediction.</p>
          </div>
          <div class="{wallet_class}">
            <span>Wallet</span>
            <strong>{html.escape(wallet_title)}</strong>
            <p>{html.escape(wallet_copy)}</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
