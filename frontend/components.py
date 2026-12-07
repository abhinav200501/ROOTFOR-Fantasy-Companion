import html
import streamlit as st


def fmt_points(value):
    number = float(value)
    if number.is_integer():
        return f"{number:.0f}"
    return f"{number:.1f}"


def signal_tone(leverage):
    if leverage > 0.01:
        return "good", "Root for"
    if leverage < -0.01:
        return "bad", "Root against"
    return "neutral", "Low differential"


def render_hero(event, index, total):
    st.markdown(
        f"""
        <section class="rf-hero">
          <div>
            <p class="rf-eyebrow">Live fantasy leverage</p>
            <h1>ROOTFOR</h1>
            <p class="rf-lede">Know who to root for from your contest, not just the scoreboard.</p>
          </div>
          <div class="rf-now">
            <span>Now playing</span>
            <strong>{event['over']}.{event['ball']}</strong>
            <p>{html.escape(event['description'])}</p>
            <em>Ball {index + 1} of {total}</em>
          </div>
        </section>
        <p class="rf-note">Demo contest of 100 simulated entries. Illustrative scoring, not an official Dream11 feed.</p>
        """,
        unsafe_allow_html=True,
    )


def render_metrics(points, rank, event):
    st.markdown(
        f"""
        <div class="rf-metrics">
          <div class="rf-metric"><span>Fantasy points</span><strong>{fmt_points(points)}</strong></div>
          <div class="rf-metric"><span>Contest rank</span><strong>#{rank}</strong></div>
          <div class="rf-metric"><span>This delivery</span><strong>{event['over']}.{event['ball']}</strong></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_signal(row, message):
    tone, label = signal_tone(row["leverage"])
    ownership = max(0.0, min(100.0, float(row["ownership_pct"])))
    st.markdown(
        f"""
        <article class="rf-signal rf-{tone}">
          <div>
            <span class="rf-pill">{label}</span>
            <h3>{html.escape(str(row['player']))}</h3>
            <p class="rf-copy">{html.escape(message)}</p>
          </div>
          <div class="rf-stats">
            <div class="rf-stat"><small>Relative impact</small><b>{row['leverage']:+.1f}</b></div>
            <div class="rf-stat"><small>Your points / field</small><b>{fmt_points(row['your_points'])} / {fmt_points(row['avg_opponent_points'])}</b></div>
            <div class="rf-stat">
              <small>Opponent ownership {ownership:.0f}%</small>
              <div class="rf-bar"><i style="width:{ownership:.1f}%"></i></div>
            </div>
          </div>
        </article>
        """,
        unsafe_allow_html=True,
    )


def render_xi(my_team):
    chips = []
    for player in my_team["players"]:
        badge = ""
        if player == my_team["captain"]:
            badge = "<b>C</b>"
        elif player == my_team["vice_captain"]:
            badge = "<b>VC</b>"
        chips.append(f'<span class="rf-chip">{html.escape(player)}{badge}</span>')
    st.markdown(
        f"""
        <p class="rf-panel-title">Your fantasy XI</p>
        <div class="rf-xi">{''.join(chips)}</div>
        """,
        unsafe_allow_html=True,
    )


def render_leaderboard(standings, limit=10):
    body = []
    for _, row in standings.head(limit).iterrows():
        klass = "rf-you" if row["team_id"] == "YOU" else ""
        body.append(
            "<tr class='%s'><td>%s</td><td>%s</td><td>%s</td></tr>"
            % (
                klass,
                int(row["rank"]),
                html.escape(str(row["team_name"])),
                fmt_points(row["points"]),
            )
        )
    st.markdown(
        f"""
        <p class="rf-panel-title">Contest leaderboard</p>
        <table class="rf-table">
          <thead><tr><th>Rank</th><th>Team</th><th>Points</th></tr></thead>
          <tbody>{''.join(body)}</tbody>
        </table>
        """,
        unsafe_allow_html=True,
    )
