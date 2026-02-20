import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from agents.retriever_agent import HRRetrieverAgent
from agents.process_agent import HRProcessAgent
from agents.orchestrator import OrchestratorAgent
from agents.voice_agent import VoiceAgent
from memory.conversation_memory import ConversationMemory

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="HR Onboarding Productivity Copilot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 HR Onboarding Productivity Copilot")
st.caption("Multi-Agent • Policy-Grounded • Process-Aware")

# ---------------- SESSION STATE (SINGLE SOURCE OF TRUTH) ----------------
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory(max_turns=8)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_answer" not in st.session_state:
    st.session_state.last_answer = None

if "audio_generated" not in st.session_state:
    st.session_state.audio_generated = False

if "audio_path" not in st.session_state:
    st.session_state.audio_path = None

# ---------------- AGENTS ----------------
orchestrator = OrchestratorAgent()
retriever = HRRetrieverAgent()
process_agent = HRProcessAgent()

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("Controls")
    show_intent = st.checkbox("Show intent & routing reason", value=True)

    if st.button("Clear conversation"):
        st.session_state.memory = ConversationMemory(max_turns=8)
        st.session_state.chat_history = []
        st.session_state.last_answer = None
        st.session_state.audio_generated = False
        st.session_state.audio_path = None
        st.rerun()

# ---------------- CHAT HISTORY ----------------
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

# ---------------- USER INPUT ----------------
user_query = st.chat_input("Ask an HR onboarding question...")

if user_query:
    # Reset voice state for new question
    st.session_state.audio_generated = False
    st.session_state.audio_path = None

    # Show user message
    st.session_state.chat_history.append(("user", user_query))
    with st.chat_message("user"):
        st.markdown(user_query)

    st.session_state.memory.add_user(user_query)

    # -------- ORCHESTRATION --------
    intent, reason = orchestrator.classify_intent(
        user_query,
        st.session_state.memory.context_text()
    )

    # -------- RETRIEVAL + REASONING --------
    docs = retriever.retrieve(user_query)
    answer = process_agent.reason(
        docs,
        user_query,
        st.session_state.memory.context_text()
    )

    st.session_state.memory.add_assistant(answer)
    st.session_state.last_answer = answer

    # -------- ASSISTANT OUTPUT --------
    with st.chat_message("assistant"):
        if show_intent:
            st.markdown(
                f"**Intent:** `{intent}`  \n"
                f"**Router reason:** {reason}\n\n---"
            )

        st.markdown(answer)

# ---------------- VOICE CONTROLS (PERSISTENT) ----------------
if st.session_state.last_answer:
    st.markdown("---")
    st.subheader("🔊 Listen")

    if not st.session_state.audio_generated:
        if st.button("Generate voice"):
            voice = VoiceAgent()
            audio_path = voice.speak(st.session_state.last_answer)

            st.session_state.audio_generated = True
            st.session_state.audio_path = audio_path
            st.rerun()
    else:
        st.audio(st.session_state.audio_path, format="audio/mp3")
