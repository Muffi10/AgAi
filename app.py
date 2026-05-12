import streamlit as st
import time
from agent_core import AutonomousAgent
from benchmark_tasks import BENCHMARK_TASKS

st.set_page_config(page_title="ASTRA Agent", layout="wide")

# ───────────────────────── SESSION ───────────────────────── #

if "history" not in st.session_state:
    st.session_state.history = []

# ───────────────────────── SIDEBAR ───────────────────────── #

st.sidebar.title("⚡ ASTRA")

st.sidebar.markdown("Uses Groq Llama 3.1")

# ───────────────────────── TABS ───────────────────────── #

tab1, tab2, tab3, tab4 = st.tabs([
    "🚀 Task Runner",
    "📊 Benchmark",
    "📜 History",
    "🧠 Framework Lab"
])

# ───────────────────────── TAB 1 ───────────────────────── #

with tab1:
    st.title("Autonomous Agent Runner")

    task = st.text_area("Enter Task")

    if st.button("Run Agent"):

        agent = AutonomousAgent()

        box = st.empty()

        for trace in agent.run_streaming(task):
            with box.container():
                for t in trace:
                    st.write(f"[{t['type']}] {t['text']}")

        st.success(agent.result)

        st.session_state.history.append({
            "task": task,
            "result": agent.result
        })

# ───────────────────────── TAB 2 ───────────────────────── #

with tab2:
    st.title("Benchmark Suite")

    if st.button("Run Benchmarks"):

        results = []

        for t in BENCHMARK_TASKS:

            agent = AutonomousAgent()

            for _ in agent.run_streaming(t["task"]):
                pass

            results.append((t["name"], agent.result))

        for r in results:
            st.markdown(f"### {r[0]}")
            st.write(r[1])

# ───────────────────────── TAB 3 ───────────────────────── #

with tab3:
    st.title("History")

    for h in st.session_state.history:
        with st.expander(h["task"]):
            st.write(h["result"])

# ───────────────────────── TAB 4 ───────────────────────── #

with tab4:
    st.title("🧠 Agent Framework Lab")

    topic = st.text_input(
        "What are you building?",
        placeholder="e.g. a chatbot, a document Q&A app, a multi-step agent..."
    )

    choice = st.selectbox("Compare", ["LangChain vs LlamaIndex", "LangChain only", "LlamaIndex only"])

    if st.button("Analyze") and topic:
        agent = AutonomousAgent()
        prompt = f"""
        The user is building: "{topic}"
        Compare LangChain and LlamaIndex for this use case.
        Cover: which is better suited, key features to use, gotchas, and a verdict.
        Be specific to their use case, not generic.
        FINAL ANSWER: <your analysis>
        """
        for _ in agent.run_streaming(prompt):
            pass
        st.markdown(agent.result.replace("FINAL ANSWER:", "").strip())

    st.markdown("---")
    st.subheader("Quick Reference")
    st.table({
        "Feature": ["Primary use", "Agents", "RAG / Docs", "Tool usage", "Best for"],
        "LangChain": ["Agents & workflows", "✅ Native", "⚠️ Add-on", "✅ Strong", "Multi-step reasoning"],
        "LlamaIndex": ["RAG & retrieval", "⚠️ Limited", "✅ Native", "⚠️ Limited", "Knowledge Q&A"],
    })
    st.title("🧠 Agent Framework Lab")

    choice = st.selectbox("Framework", ["LangChain", "LlamaIndex"])

    if choice == "LangChain":
        st.header("LangChain")
        st.write("Agent + tools + chains framework")

        st.code("from langchain.agents import initialize_agent")

        st.info("Used for building tool-based agents")

    else:
        st.header("LlamaIndex")
        st.write("RAG + document indexing framework")

        st.code("from llama_index import VectorStoreIndex")

        st.info("Used for knowledge-based AI systems")

    st.markdown("---")
    st.write("### Key Difference")

    st.table({
        "LangChain": ["Agents", "Workflows", "Tool usage"],
        "LlamaIndex": ["RAG", "Documents", "Retrieval"]
    })