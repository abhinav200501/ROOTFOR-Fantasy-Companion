# ROOTFOR

ROOTFOR is a fantasy-cricket contest companion that explains the *relative* impact of match events on your simulated contest.

## Features
- Ball-by-ball replay with sample events
- Simulated 100-entry fantasy contest
- Fantasy scoring engine with captain/vice-captain multipliers
- Player ownership and relative leverage calculations
- Rank recalculation across simulated teams
- Heart vs Wallet panel
- Optional Groq-powered explanations

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
2. Activate it:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and add your Groq API key. The app still works without it; AI explanations will show setup guidance.
5. Run:
   ```bash
   streamlit run app.py
   ```

## Tests
```bash
pytest
```

## Important demo limitations
All contest entries and events are illustrative simulated data. This is not connected to Dream11 and does not fetch private contest lineups. The sample scoring rules are simplified examples, not a claim that they reproduce the current official Dream11 scoring system. Replace them with the applicable official rules before using real match data.

The demo leverage calculation compares your event points with average opponent event points. Exact rank movement is calculated by recomputing the full simulated leaderboard.
