"""
XU Student Services Portal — Streamlit Demo

Calls n8n Webhook, displays results by decision type, and shows KPI.
Run: streamlit run app/portal.py
"""

from pathlib import Path
from typing import Optional

import requests
import streamlit as st

# Config
PROJECT_ROOT = Path(__file__).resolve().parent.parent
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/student-inquiry"
DEMO_FLOWS_PATH = PROJECT_ROOT / "data" / "scenarios" / "demo_flows.json"

# Preset example inquiries (one-click for demo & testing)
PRESET_INQUIRIES = [
    ("📄 DF001: Invoice download", "How do I download my tuition invoice for this semester?"),
    ("📝 DF002: Add course", "I need to add a course after deadline and my advisor has already approved by email."),
    ("🚨 DF003: Payment dispute", "My card was charged twice and I want this escalated immediately."),
    ("🎓 Certificate pickup", "When can I pick up my certificate?"),
]

# Session state for KPI (in-memory, resets on refresh)
if "auto_resolve_count" not in st.session_state:
    st.session_state.auto_resolve_count = 0
if "ticket_count" not in st.session_state:
    st.session_state.ticket_count = 0
if "escalation_count" not in st.session_state:
    st.session_state.escalation_count = 0


def load_demo_flows():
    """Load preset demo scenarios."""
    if DEMO_FLOWS_PATH.exists():
        import json

        with open(DEMO_FLOWS_PATH) as f:
            return json.load(f)
    return []


def _normalize_n8n_response(data) -> dict:
    """Extract payload from n8n response: [{"json": {...}}] or [{...}] or {...}."""
    if isinstance(data, list) and len(data) > 0:
        first = data[0]
        if isinstance(first, dict):
            # n8n items format: {"json": {"decision": ..., "answer": ...}}
            if "json" in first and isinstance(first["json"], dict):
                return first["json"]
            # direct: {"decision": ..., "answer": ...}
            return first
        return {"answer": str(first)}
    if isinstance(data, dict):
        if "json" in data and isinstance(data["json"], dict):
            return data["json"]
        return data
    return {"answer": str(data)}


def submit_inquiry(query: str, user: str = "portal-user") -> Optional[dict]:
    """POST to n8n Webhook."""
    try:
        r = requests.post(
            N8N_WEBHOOK_URL,
            json={"query": query, "user": user},
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        # n8n may return [{...}] or [{"json": {...}}] — normalize to flat dict
        return _normalize_n8n_response(data)
    except requests.RequestException as e:
        st.error(f"Request failed: {e}")
        return None


def update_kpi(decision: str):
    """Update session KPI counters."""
    if decision in ("auto_resolve", "auto-resolve"):
        st.session_state.auto_resolve_count += 1
    elif decision in ("create_ticket", "create-ticket"):
        st.session_state.ticket_count += 1
    elif decision in ("escalate", "escalate_human", "escalate-human"):
        st.session_state.escalation_count += 1


def main():
    st.set_page_config(
        page_title="XU Student Services",
        page_icon="🎓",
        layout="centered",
    )

    st.title("🎓 XU Student Services — Welcome Center")
    st.caption("AI-powered inquiry handling • Sandbox Demo")

    # Preset example inquiries — one-click select for demo & testing
    st.subheader("Example inquiries (click to fill)")
    cols = st.columns(4)
    for i, (label, msg) in enumerate(PRESET_INQUIRIES):
        with cols[i]:
            if st.button(label, key=f"preset_{i}"):
                st.session_state.preset_query = msg

    # Input (do NOT clear preset_query — it must persist so Submit has the value)
    query = st.text_area(
        "Enter your question",
        value=st.session_state.get("preset_query", ""),
        placeholder="e.g. How do I download my tuition invoice for this semester?",
        height=100,
    )

    submitted = st.button("Submit", type="primary")

    if submitted and not query.strip():
        st.warning("Please enter a question or click an example above.")
    elif submitted and query.strip():
        with st.spinner("Processing... (may take up to 2 min)"):
            result = submit_inquiry(query.strip())

        if result:
            decision = result.get("decision", "unknown")
            # n8n may use "message" instead of "answer"
            answer = result.get("answer") or result.get("message", "—")
            update_kpi(decision)

            # Display by decision type
            st.divider()
            st.subheader("📋 Processing Result")

            if decision in ("auto_resolve", "auto-resolve"):
                st.success("✅ Auto-resolved — no ticket created")
                st.info("**Answer:**")
                st.write(answer)
            elif decision in ("create_ticket", "create-ticket"):
                st.warning("📝 Ticket created and routed")
                st.write(f"**Category:** {result.get('category', '—')}")
                st.write(f"**Route:** {result.get('route', '—')}")
                st.write(f"**Response:** {answer}")
            elif decision in ("escalate", "escalate_human", "escalate-human"):
                st.error("🚨 Escalated to human")
                st.write(f"**Reason:** {result.get('reason', 'Sensitive / dispute detected')}")
                st.write(f"**Route:** {result.get('route', '—')}")
                st.write(f"**Acknowledgment:** {answer}")
            else:
                st.info("**Response:**")
                st.write(answer if answer != "—" else str(result))

            with st.expander("Raw response"):
                st.json(result)
        else:
            st.error(
                "Request failed. Check: (1) n8n running at http://localhost:5678 "
                "(2) Webhook 'student-inquiry' is active (3) Dify is running."
            )

    # KPI section
    st.divider()
    st.subheader("📊 KPI Overview")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Auto-resolved", st.session_state.auto_resolve_count, help="No ticket created")
    with c2:
        st.metric("Tickets created", st.session_state.ticket_count, help="Routed to department")
    with c3:
        st.metric("Escalated", st.session_state.escalation_count, help="Human handoff")

    total = (
        st.session_state.auto_resolve_count
        + st.session_state.ticket_count
        + st.session_state.escalation_count
    )
    if total > 0:
        rate = 100 * st.session_state.auto_resolve_count / total
        st.caption(f"Automation rate (deflection): {rate:.0f}%")


if __name__ == "__main__":
    main()
