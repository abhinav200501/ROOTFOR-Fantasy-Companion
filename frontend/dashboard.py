import streamlit as st
from data.sample_data import build_demo
from engine.scoring import score_team
from engine.leverage import calculate_event_leverage, classify_rooting
from engine.rank_calculator import rank_teams
from frontend.theme import inject_theme
from frontend.components import render_hero, render_metrics, render_signal, render_xi, render_leaderboard
from frontend.timeline import render_timeline
from frontend.heart_vs_wallet import render_heart_vs_wallet
from frontend.chat_ui import render_chat


def render_dashboard():
    inject_theme()
    teams, my_team, events, rules = build_demo()

    if "event_index" not in st.session_state:
        st.session_state.event_index = 0

    idx = st.session_state.event_index
    played = events[: idx + 1]
    event = events[idx]
    points = score_team(my_team, played, rules)
    standings = rank_teams(teams, played, rules)
    rank = int(standings.loc[standings.team_id == "YOU", "rank"].iloc[0])

    _render_sidebar(idx, len(events), event)
    render_hero(event, idx, len(events))
    _render_ball_rail(events, idx)
    render_metrics(points, rank, event)

    st.markdown('<p class="rf-section-label">Who should you root for?</p>', unsafe_allow_html=True)
    impacts = calculate_event_leverage(event, my_team, teams, rules)
    if impacts.empty:
        st.info("No fantasy-relevant player impact for this event.")
    else:
        for _, row in impacts.iterrows():
            _, message = classify_rooting(row["leverage"])
            render_signal(row, message)

    left, right = st.columns([1.15, 0.85], gap="large")
    with left:
        render_timeline(played)
    with right:
        render_heart_vs_wallet(event, my_team)
        render_chat(event, impacts, rank, points)

    board, xi = st.columns([1.05, 0.95], gap="large")
    with board:
        render_leaderboard(standings)
    with xi:
        render_xi(my_team)


def _render_sidebar(idx, total, event):
    st.sidebar.markdown(
        """
        <p class="rf-eyebrow">Match desk</p>
        <p class="rf-display" style="font-size:1.7rem;margin:0 0 0.2rem;">Replay</p>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.caption(f"{event['description']}")
    st.sidebar.progress((idx + 1) / total, text=f"Event {idx + 1} of {total}")
    previous, nxt = st.sidebar.columns(2)
    if previous.button("Previous", disabled=idx == 0, width="stretch"):
        st.session_state.event_index -= 1
        st.rerun()
    if nxt.button("Next ball", type="primary", disabled=idx >= total - 1, width="stretch"):
        st.session_state.event_index += 1
        st.rerun()
    if st.sidebar.button("Reset match", width="stretch"):
        st.session_state.event_index = 0
        st.rerun()


def _render_ball_rail(events, idx):
    columns = st.columns(len(events))
    for position, event in enumerate(events):
        label = f"{event['over']}.{event['ball']}"
        if columns[position].button(
            label,
            key=f"rail_{event['event_id']}",
            type="primary" if position == idx else "secondary",
            width="stretch",
        ) and position != idx:
            st.session_state.event_index = position
            st.rerun()
