# Agentic AI — Hands-on Course (DriveReady OPC 2026)

**Author:** Neha  
**Roll Number:** `24B11AI316`  

Welcome to my **Agentic AI** hands-on repository. Across Days 1–7, this project builds a complete, production-style customer service and booking assistant for **GreenCraft Plant & Terrarium Studio** — a modern indoor plant care, repotting, and custom terrarium studio.

---

## 🛠️ Course Curriculum Overview

| Day | Topic | Highlights | Notebook & Docs |
| :--- | :--- | :--- | :--- |
| **Day 1** | **LLM Basics & Prompt Safety** | ChatGroq setup, persona system prompting, `ask()` helper, Meta Prompt Guard safety filter | [`AgenticAI_Day1.ipynb`](Day-1/AgenticAI_Day1.ipynb)<br>[`README_Day1.md`](Day-1/README_Day1.md) |
| **Day 2** | **Data Structures & Error Handling** | OpenAI-compatible client, service catalog dictionaries, booking schemas, JSON serialization, logging decorators, rate-limit retries | [`AgenticAI_Day2.ipynb`](Day-2/AgenticAI_Day2.ipynb)<br>[`README_Day2.md`](Day-2/README_Day2.md) |
| **Day 3** | **LCEL Chains & CSV Evaluation** | LangChain Expression Language (LCEL), `ChatPromptTemplate`, `MessagesPlaceholder`, `StrOutputParser`, automated testing with `test.csv` | [`AgenticAI_Day3.ipynb`](Day-3/AgenticAI_Day3.ipynb)<br>[`README_Day3.md`](Day-3/README_Day3.md) |
| **Day 4** | **Tool-Using Agents** | Pydantic data validation, `@tool` decorators (`get_price`, `is_open`, `log_booking`), tool-calling agent with `create_agent`, execution trace inspection | [`AgenticAI_Day4.ipynb`](Day-4/AgenticAI_Day4.ipynb)<br>[`README_Day4.md`](Day-4/README_Day4.md) |
| **Day 5** | **Vector Search & Memory (RAG)** | ChromaDB vector store, semantic `search_faq` tool, LangGraph `InMemorySaver` checkpointer for thread-based conversational memory | [`AgenticAI_Day5.ipynb`](Day-5/AgenticAI_Day5.ipynb)<br>[`README_Day5.md`](Day-5/README_Day5.md) |
| **Day 6** | **Multi-Agent Routing with LangGraph** | Structured Pydantic intent classification, `StateGraph` workflow with conditional routing, specialized sub-agents (`faq_agent`, `booking_agent`), streaming updates | [`AgenticAI_Day6.ipynb`](Day-6/AgenticAI_Day6.ipynb)<br>[`README_Day6.md`](Day-6/README_Day6.md) |
| **Day 7** | **VS Code, Hand-offs & Owner Approval** | Standalone project structure, virtual environments, agent hand-offs, `interrupt()` human-in-the-loop owner approval, replay side-effect analysis | [`graph.py`](Day-7/graph.py)<br>[`README.md`](Day-7/README.md) |

---

## 🌿 Domain Example: GreenCraft Plant & Terrarium Studio
All seven days are unified around **GreenCraft Plant & Terrarium Studio**:
- **Services & Pricing**: Terrarium workshop (Rs 1,600), Plant repotting (Rs 750), Soil health check (Rs 400, waived upon repotting or terrarium booking).
- **Studio Timings**: Monday–Saturday: 10:00 AM – 8:00 PM, Sunday: 11:00 AM – 5:00 PM.
- **Policies**: 14-day foliage health guarantee, 1–2 hour standard repotting turnaround, doorstep plant pickup/delivery within 10 km (free over Rs 1,500), and organic sterile soil blends.

---

## 🚀 Getting Started

### Prerequisites
- Google Colab or Jupyter Notebook environment
- A Groq API key (sign up for free at [console.groq.com](https://console.groq.com))

### Environment Setup
In Google Colab, add `GROQ_API_KEY` under the **Secrets** tab (key icon in the left sidebar) and enable notebook access.

### Execution
Open any day's notebook (e.g. `AgenticAI_Day1.ipynb`) in Google Colab or Jupyter and run the cells sequentially.
