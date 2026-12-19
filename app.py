"""DealMemory.ai - stateless baseline vs Hindsight-powered deal intelligence."""
import os
import re

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

import memory
from seed_data import SAMPLE_OBJECTIONS, SEED_DEALS

load_dotenv()
st.set_page_config(page_title="DealMemory.ai", page_icon="🧠", layout="wide")

MODELS = ["openai/gpt-oss-120b", "qwen/qwen3-32b"]  # primary, fallback
GROQ_KEY = os.getenv("GROQ_API_KEY", "")
groq_client = Groq(api_key=GROQ_KEY) if GROQ_KEY else None

SYSTEM = ("You are an expert enterprise B2B sales coach. Be concrete and concise. "
          "Output: 1) Call brief (3-5 bullets), 2) Rebuttal script (what to say, in first person), "
          "3) Risks and next steps.")


# ---------- LLM helper with model fallback ----------
def llm(prompt: str) -> tuple[str, str]:
    """Call Groq; try primary model then fallback. Returns (text, model_or_error)."""
    if not groq_client:
        return "Groq API key not set.", "error"
    last = ""
    for model in MODELS:
        try:
            r = groq_client.chat.completions.create(
                model=model, temperature=0.4, max_tokens=1500,
                messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}],
            )
            text = r.choices[0].message.content or ""
            text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()  # qwen reasoning tags
            return text, model
        except Exception as e:
            last = f"{model}: {e}"
    return f"LLM error - {last}", "error"


# ---------- Sidebar ----------
with st.sidebar:
    st.title("🧠 DealMemory.ai")
    st.caption("Deal intelligence with persistent memory")
    h_ok, h_msg = memory.check_connection()
    st.markdown(f"{'🟢' if h_ok else '🔴'} **Hindsight**: {h_msg}")
    st.markdown(f"{'🟢' if groq_client else '🔴'} **Groq**: {'Key loaded' if groq_client else 'GROQ_API_KEY missing'}")
    st.divider()
    if st.button("🌱 Seed 6 Past Deal Interactions", use_container_width=True, disabled=not memory.configured()):
        bar, fails = st.progress(0.0), []
        for i, d in enumerate(SEED_DEALS):
            ok, msg = memory.retain(d["content"], d["context"])
            if not ok:
                fails.append(f"{d['account']}: {msg}")
            bar.progress((i + 1) / len(SEED_DEALS))
        if fails:
            st.error("Some deals failed:\n" + "\n".join(fails))
        else:
            st.success("Seeded 6 deals. Hindsight may take a few seconds to process them.")
    st.caption("Accounts in memory: " + ", ".join(d["account"] for d in SEED_DEALS))

tab1, tab2 = st.tabs(["🎯 Prepare Call / Handle Objection", "📝 Log Call Outcome / Teach Agent"])

# ---------- Tab 1 ----------
with tab1:
    def load_sample(key):
        st.session_state["objection"] = SAMPLE_OBJECTIONS[key]

    accounts = ["(New / unknown prospect)"] + [d["account"] for d in SEED_DEALS]
    account = st.selectbox("Prospect account", accounts)
    c1, c2 = st.columns(2)
    for col, key in zip((c1, c2), SAMPLE_OBJECTIONS):
        col.button(f"⚡ Load sample: {key}", on_click=load_sample, args=(key,), use_container_width=True)
    objection = st.text_area("Incoming email / call note / objection", key="objection", height=170,
                             placeholder="Paste the prospect's message here...")

    if st.button("🚀 Generate Strategy", type="primary", disabled=not objection.strip()):
        acct_line = "" if account.startswith("(") else f"Prospect account: {account}\n"
        left, right = st.columns(2)

        # LEFT: stateless baseline
        with left:
            st.subheader("❌ Baseline Agent (No Memory)")
            with st.spinner("Thinking..."):
                base, used = llm(f"{acct_line}Prospect message:\n{objection}\n\nGive a sales strategy.")
            st.markdown(base)
            st.caption(f"Model: {used}")

        # RIGHT: Hindsight-powered
        with right:
            st.subheader("✅ Hindsight Agent (With Memory)")
            with st.spinner("Recalling deal history..."):
                query = (f"{acct_line}{objection}\nPast objections, competitors, stakeholder concerns, "
                         "pricing discussions, and which rebuttals worked or failed in similar deals.")
                snippets, err = memory.recall(query)
            if err:
                st.warning(f"Recall issue: {err}")
            with st.expander(f"🧩 Recalled memory ({len(snippets)} snippets)", expanded=True):
                if not snippets:
                    st.info("No memories found. Click 'Seed 6 Past Deal Interactions' first.")
                for s in snippets:
                    st.markdown(f"> **[{s['type']}]** {s['text']}")
            mem_block = "\n".join(f"- {s['text']}" for s in snippets) or "(none)"
            with st.spinner("Writing personalized brief..."):
                mem_resp, used2 = llm(
                    f"{acct_line}Prospect message:\n{objection}\n\n"
                    f"MEMORY FROM PAST DEALS AND INTERACTIONS:\n{mem_block}\n\n"
                    "Using ONLY facts in memory plus the message, write a personalized call brief and rebuttal script. "
                    "Explicitly cite past objections, competitors, stakeholder concerns, and the responses that worked "
                    "or failed (name the deal). Do not invent facts not in memory.")
            st.markdown(mem_resp)
            st.caption(f"Model: {used2}")

# ---------- Tab 2 ----------
with tab2:
    st.markdown("Log a call so the agent learns instantly.")
    with st.form("log_form", clear_on_submit=False):
        a, b = st.columns(2)
        acct = a.text_input("Account name")
        stake = b.text_input("Stakeholder (name, role)")
        obj = st.text_area("Objection raised", height=80)
        c, d = st.columns(2)
        comp = c.text_input("Competitor mentioned")
        price = d.text_input("Pricing discussion")
        approach = st.text_area("Approach tried", height=80)
        result = st.radio("Outcome of approach", ["Worked", "Failed"], horizontal=True)
        submitted = st.form_submit_button("💾 Save to Hindsight Memory", type="primary")
    if submitted:
        if not acct.strip() or not obj.strip():
            st.error("Account name and objection are required.")
        else:
            note = (f"Account: {acct}. Stakeholder: {stake or 'unknown'}. Objection raised: {obj}. "
                    f"Competitor mentioned: {comp or 'none'}. Pricing discussion: {price or 'none'}. "
                    f"Approach tried: {approach or 'not recorded'}. This approach {result.upper()}.")
            ok, msg = memory.retain(note, f"Call log for {acct}, outcome: {result}")
            if ok:
                st.success(f"✅ Saved to Hindsight memory ({msg}). Go to Tab 1 and regenerate to see it recalled.")
                st.code(note, language="text")
            else:
                st.error(f"Could not save: {msg}")
