🤖 AI Agent Engineering: Building Production-Ready AI Systems

A progressive, day-by-day repository documenting the development of production-ready AI agents—moving from foundational LLM chatbots to autonomous, multi-agent systems.

Philosophy: Experiment → Understand → Build

🎯 System Architecture & Progression

Capabilities are progressively layered across iterations to build sophisticated AI applications:

LLMs ──▶ Memory ──▶ Tools ──▶ RAG ──▶ Agents ──▶ Planning ──▶ MCP ──▶ Multi-Agent Systems


🛠️ Core Tech Stack & Concepts

Languages: Python

Frameworks: LangGraph, CrewAI, LangChain

Core Concepts: Prompt Engineering, Conversation Memory, Tool Calling, Retrieval-Augmented Generation (RAG), Model Context Protocol (MCP), Agentic Planning, Multi-Agent Orchestration, Deployment

📅 21-Day Engineering Roadmap

Phase 1: Foundation (Days 1–6)

[x] Day 1: Basic AI Chatbot in Python

[x] Day 2: Stateful Conversation Memory

[x] Day 3: Prompt Engineering & Dynamic System Prompts (Current Milestone)

Key Concepts: System prompts, behavioral design, dynamic assistant configuration based on user input.

Project: Multi-Role AI Assistant capable of switching personalities and configurations dynamically.

[x] Day 4: Tool Calling & Function Execution

[ ] Day 5: Document Processing & Parsing

[ ] Day 6: Retrieval-Augmented Generation (RAG) Pipeline

Phase 2: Autonomous Agents & Protocols (Days 7–13)

[ ] Day 7: Core AI Agent Architecture

[ ] Day 8: Model Context Protocol (MCP) Integration

[ ] Day 9: Autonomous Agent Loops

[ ] Day 10: Advanced Agent Planning & Reasoning

[ ] Day 11: Long-Term & Short-Term Memory Engineering

[ ] Day 12: Advanced RAG Architectures

[ ] Day 13: Deep Dive into Custom MCP Servers & Clients

Phase 3: Orchestration & Production (Days 14–15)

[ ] Day 14: Multi-Agent Systems & Orchestration

[ ] Day 15: Productionizing AI Agents (Evaluation, Monitoring, Reliability)

Phase 4: Agent Engineering Frameworks (Days 16–19)

[ ] Day 16–17: Graph-Based Workflows with LangChain & LangGraph

[ ] Day 18–19: Role-Based Collaborative Agents with CrewAI

Phase 5: Capstone System (Days 20–21)

[ ] Day 20: AI Research Agent (Automated research, source verification, note-taking, structured reporting)

[ ] Day 21: Full-Stack Deployment of the Research AI Agent Platform

📂 Repository Structure

Each day's implementation, experiments, and standalone demos are organized into their respective directories:

├── Day-01-First-AI-Chatbot/
├── Day-02-Conversation-Memory/
├── Day-03-Multi-Role-AI-Assistant/   <-- Latest Update
└── ...


🚀 Getting Started

To run any of the daily implementations locally:

Clone the repository:

git clone https://github.com/Rit1791/21-Day-AI-Agent.git
cd 21-Day-AI-Agent


Set up a virtual environment:

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


Install dependencies & configure environment variables:
Navigate to the specific day's folder, install the required packages, and add your API keys to a .env file.

cd Day-03-Multi-Role-AI-Assistant
pip install -r requirements.txt
