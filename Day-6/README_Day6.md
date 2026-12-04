# Agentic AI — Day 6

**Author:** Neha (`24B11AI316`)

## Overview
This notebook demonstrates building an end-to-end multi-agent message classification and conditional routing workflow with **LangGraph** for **GreenCraft Plant & Terrarium Studio**.

## What you'll work on
- Initialize `ChatGroq` with structured output capabilities.
- Define a structured Pydantic `Intent` model with categories:
  - `booking`: Customer wants to schedule or book a plant-care service or terrarium workshop.
  - `faq`: Customer asks about service prices, turnaround times, policies, or studio timings.
  - `other`: Customer greetings or inquiries unrelated to plant-care services.
- Define `StudioState` using `TypedDict` to track message content, detected intent, and generated reply.
- Construct specialized sub-agents:
  - `faq_agent`: Equipped with `search_faq`, `get_price`, and `is_open`.
  - `booking_agent`: Equipped with `get_price` and `log_booking`.
- Build a `StateGraph` workflow:
  - Add classification and handler nodes (`classify`, `faq`, `booking`, `other`).
  - Add conditional edges based on intent routing.
- Compile and stream state updates through the graph.
- Visualize the architecture using Mermaid graph diagrams.
- Test routing across diverse customer scenarios (delivery inquiries, repotting bookings, greetings, soil policy checks).

## Requirements
- Google Colab or Jupyter.
- A Groq API key stored as `GROQ_API_KEY` in Colab Secrets.
- Packages: `langchain`, `langchain-groq`, `langgraph`, `pydantic`, `typing_extensions`.

## How to run
1. Open `AgenticAI_Day6.ipynb` in Google Colab or Jupyter.
2. Run the environment and package setup cells.
3. Define the structured schemas, graph state, and sub-agents.
4. Compile the `StateGraph` and visualize the execution diagram.
5. Stream test messages and observe intent classification and handler dispatching.

## Learning outcome
You will understand how to orchestrate complex agentic systems as state machines using LangGraph, classifying user inputs and dispatching tasks to dedicated specialized sub-agents and toolsets.

## Notes
The routing nodes and state structure can be customized or extended with additional intents (e.g., botanist escalation, order status tracking).
