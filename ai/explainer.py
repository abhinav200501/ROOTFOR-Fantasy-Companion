import json
from ai.groq_client import chat
from ai.prompts import SYSTEM_PROMPT
from ai.context_builder import build_event_context

def explain_event(event, impacts, rank, points):
    context = build_event_context(event, impacts, rank, points)
    return chat([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Explain this match impact: " + json.dumps(context)},
    ])

def answer_question(question, event, impacts, rank, points):
    if not question.strip():
        return "Type a question first."
    context = build_event_context(event, impacts, rank, points)
    return chat([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Question: {question}\nContext: {json.dumps(context)}"},
    ])
