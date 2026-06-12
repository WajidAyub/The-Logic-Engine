# The Logic Engine: Deterministic AI Guardrails 🛡️

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Architecture](https://img.shields.io/badge/Architecture-Hybrid_IPO-success)
![Complexity](https://img.shields.io/badge/Algorithmic_Complexity-O(1)-orange)

**Phase 1 of the DecodeLabs Enterprise AI Series.**

In the era of Generative AI, Large Language Models (LLMs) are incredibly powerful but fundamentally probabilistic (System 1: "The Artist"). They are prone to hallucinations, unpredictable latencies, and non-compliance with strict safety standards. 

Before integrating an LLM, a robust AI application requires a **Deterministic Control Layer** (System 2: "The Engineer"). This repository represents **Phase 1**: a highly-optimized, rule-based Logic Engine designed to act as a primary firewall and router for user input.

## 🚀 Architectural Blueprint: The IPO Model

This project is built strictly on the **Input-Process-Output (IPO) framework** to ensure 100% white-box traceability, a critical requirement for finance, healthcare, and enterprise software.

1. **Phase 1: Input & Sanitization Pipeline**
   - Raw user input is intercepted and normalized to handle casing, whitespace, and formatting variances before hitting the logic gates.
2. **Phase 2: Process (The Logic Skeleton)**
   - Inputs are routed through deterministic rule-sets to extract intent.
   - **Algorithmic Efficiency:** To prevent the structural weakness and linear `O(n)` time complexity of nested `if-elif` ladders, this engine utilizes Hash Maps (Dictionaries). This provides an atomic `O(1)` direct-access lookup operation, regardless of the knowledge base size.
3. **Phase 3: Hybrid Architecture (Output & Fallback)**
   - If a deterministic rule matches, an **Instant Response** is delivered, ensuring maximum speed, zero hallucination risk, and strict compliance.
   - If no rule matches, the request is cleanly routed to the probabilistic LLM core (to be integrated in Phase 2).

## 🛠️ Key Technical Features
* **Object-Oriented Design (OOP):** Encapsulated logic within the `LogicEngine` class for modular scalability.
* **Enterprise Logging:** Configured Python's native `logging` library for timestamped trace monitoring instead of standard print outputs.
* **Type Hinting:** Strict `typing` module implementation for safer integrations and better IDE linting.
* **Infinite Heartbeat Cycle:** A robust continuous `while` loop implementation with clean interrupt handling.

## 🗺️ Project Roadmap
- [x] **Phase 1: The Logic Skeleton** - Establish deterministic guardrails, sanitization, and O(1) intent mapping.
- [ ] **Phase 2: The LLM Core** - Integrate a Large Language Model (e.g., Llama, OpenAI, Gemini) to handle fallbacks.
- [ ] **Phase 3: Memory & Context** - Implement Vector Databases for long-term semantic memory.
- [ ] **Phase 4: Multi-Agent Deployment** - Finalize the enterprise AI pipeline.

## 💻 Usage

To run the Logic Engine locally in your terminal:

```bash
python chatbot.py
```

*Built as part of the DecodeLabs Industrial Training framework. Demonstrating the mastership of Control Flow, Algorithmic Efficiency, and AI Systems Architecture.*
