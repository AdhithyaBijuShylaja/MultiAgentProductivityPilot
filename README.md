

# Multi-Agent Productivity Copilot

A collaborative **multi-agent AI system** designed to autonomously search data, reason across tasks, summarize insights, and generate real-time voice responses.

Built using **LangChain multi-agent architecture**, **OpenAI models**, **Chroma vector memory**, and **ElevenLabs voice synthesis**, this project demonstrates next-generation agent collaboration and conversational AI orchestration.

---

## 🧠 Overview

Unlike single-agent systems, this project implements **specialized AI agents** that collaborate:

* 🔎 Research Agent → Retrieves relevant information
* 🧠 Reasoning Agent → Synthesizes and analyzes insights
* 📝 Summarization Agent → Produces structured outputs
* 🎙 Voice Agent → Converts responses into natural speech

The system enables autonomous reasoning with memory retention and voice-enabled interactions.

---

## 🏗 System Architecture

```id="m8w2kp"
User Prompt
     ↓
Coordinator Agent
     ↓
---------------------------------
| Research Agent               |
| (Vector Search - Chroma)     |
---------------------------------
            ↓
---------------------------------
| Reasoning Agent (GPT-4)      |
---------------------------------
            ↓
---------------------------------
| Summarization Agent          |
---------------------------------
            ↓
---------------------------------
| Voice Agent (ElevenLabs TTS) |
---------------------------------
            ↓
Spoken + Text Output
```

---

## 🔍 Core Features

* ✅ Multi-agent collaboration architecture
* ✅ Coordinator agent for task delegation
* ✅ Tool-augmented reasoning
* ✅ Vector-based memory (ChromaDB)
* ✅ Context retention across conversations
* ✅ Retrieval-Augmented Generation (RAG)
* ✅ Real-time voice synthesis (ElevenLabs)
* ✅ Modular agent specialization

---

## 🛠 Tech Stack

* Python 3.10+
* LangChain (Agents + Tools + Memory)
* OpenAI GPT-4 API
* ChromaDB (Vector Store)
* ElevenLabs API (Voice Synthesis)
* dotenv
* Optional: FastAPI / Gradio (UI)

---

## 📂 Project Structure

```id="o5i4zt"
multi-agent-productivity-copilot/
│
├── agents/
│   ├── coordinator.py
│   ├── research_agent.py
│   ├── reasoning_agent.py
│   ├── summarizer_agent.py
│   ├── voice_agent.py
│
├── memory/
│   ├── vector_memory.py
│
├── tools/
│   ├── search_tool.py
│   ├── document_loader.py
│
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

### 1️⃣ Coordinator Agent

* Receives user prompt
* Breaks task into subtasks
* Delegates to specialized agents

### 2️⃣ Research Agent

* Performs semantic search via Chroma
* Retrieves relevant documents
* Passes context to reasoning agent

### 3️⃣ Reasoning Agent

* Uses GPT-4 for deep analysis
* Synthesizes multi-source context
* Performs structured thinking

### 4️⃣ Summarization Agent

* Converts reasoning into concise output
* Formats structured response

### 5️⃣ Voice Agent

* Sends final text to ElevenLabs
* Returns high-quality spoken output

---

## 🔐 Environment Variables

Create `.env`:

```id="ax8vnt"
OPENAI_API_KEY=
ELEVENLABS_API_KEY=
CHROMA_DB_DIR=
```

---

## 🚀 Installation

```bash id="d2js9x"
git clone https://github.com/your-username/multi-agent-productivity-copilot.git
cd multi-agent-productivity-copilot
pip install -r requirements.txt
```

Run:

```bash id="j3m4bv"
python app.py
```

---

## 🧪 Example Use Cases

* “Summarize this research folder and explain key insights.”
* “Analyze meeting transcripts and provide action items.”
* “Search documents and explain findings conversationally.”
* “Give me a spoken summary of this report.”

---

## 🧠 Agent Collaboration Strategy

| Agent       | Role                           |
| ----------- | ------------------------------ |
| Coordinator | Task decomposition & routing   |
| Research    | Context retrieval              |
| Reasoning   | Deep analysis                  |
| Summarizer  | Structured response generation |
| Voice       | Text-to-speech conversion      |

---

## 📈 Key Contributions

* Demonstrates practical multi-agent orchestration
* Implements vector memory for context persistence
* Combines RAG + agent delegation
* Integrates real-time voice AI
* Showcases scalable AI system design

---

## 🔮 Future Enhancements

* Self-reflection / critic agent
* Persistent long-term memory
* Streaming voice output
* Agent-to-agent debate framework
* Web UI dashboard
* Multi-modal support (image + text)

---

## 🧩 Design Philosophy

* Specialize agents instead of overloading a single model
* Use coordination for scalability
* Separate retrieval, reasoning, and presentation layers
* Design agents as composable building blocks

---

