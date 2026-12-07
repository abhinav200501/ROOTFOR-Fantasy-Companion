
import html
import streamlit as st


def render_timeline(events):
    st.markdown(
        '<p class="rf-panel-title">Match timeline</p>',
        unsafe_allow_html=True
    )

    if not events:
        st.info("No events yet.")
        return

    latest = len(events) - 1
    items = []

    for position, ball in reversed(list(enumerate(events))):
        live = " rf-live" if position == latest else ""

        kind = (
            "Wicket"
            if ball["event_type"] == "wicket"
            else "Runs"
        )

        over = html.escape(str(ball["over"]))
        ball_number = html.escape(str(ball["ball"]))
        description = html.escape(str(ball["description"]))
        batter = html.escape(str(ball["batter"]))
        bowler = html.escape(str(ball["bowler"]))

        items.append(
            f"""
            <article class="rf-ball{live}">
                <div class="rf-over">
                    {over}.{ball_number}
                </div>
                <div>
                    <p>{description}</p>
                    <small>{kind} · {batter} · {bowler}</small>
                </div>
            </article>
            """
        )

    timeline_html = f"""
    <div class="rf-feed">
        {"".join(items)}
    </div>
    """

    st.html(timeline_html)
