# Agentic AI — Day 1

**Author:** Neha (`24B11AI316`)

## Overview
This notebook introduces an LLM-powered customer service assistant for **GreenCraft Plant & Terrarium Studio** using Groq and LangChain's Groq integration.

## What you'll work on
- Install and import `langchain_groq`.
- Configure the Groq API key using Google Colab Secrets (`GROQ_API_KEY`).
- Initialize a `ChatGroq` model with temperature controls.
- Define a system prompt containing studio facts (standard turnaround, 14-day foliage guarantee, soil health check policy) and response rules.
- Create an `ask()` helper function to send user questions to the model.
- Test prompt safety and guardrails using Meta's Prompt Guard model (`meta-llama/llama-prompt-guard-2-22m`).

## Requirements
- Google Colab or a local Jupyter environment.
- A Groq API key.
- Packages: `langchain_groq` and `groq`.
- For Google Colab, add `GROQ_API_KEY` under **Secrets** (key icon in the left sidebar) and enable notebook access.

## How to run
1. Open `AgenticAI_Day1.ipynb` in Google Colab or Jupyter.
2. Run the dependency installation and setup cells.
3. Ensure your `GROQ_API_KEY` is configured in Colab Secrets or the environment.
4. Execute the prompt definition, assistant queries, and prompt-safety check cells.

## Learning outcome
You will understand how to establish a connection to a high-speed chat model, guide its persona and business boundary logic via a system prompt, and verify input safety with guardrail models.

## Notes
The plant care services, turnaround times, and pricing are demonstration data for GreenCraft Plant & Terrarium Studio. Never hardcode or expose production API keys in source control or notebook outputs.
