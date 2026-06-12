# The Logic Engine: Deterministic AI Guardrails 🛡️

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Architecture](https://img.shields.io/badge/Architecture-Hybrid_IPO-success)
![Complexity](https://img.shields.io/badge/Algorithmic_Complexity-O(1)-orange)

In the era of Generative AI, Large Language Models (LLMs) are incredibly powerful but fundamentally probabilistic. They are prone to hallucinations, unpredictable latencies, and non-compliance with strict safety standards. 

Before integrating an LLM, a robust AI application requires a **Deterministic Control Layer**. This repository represents a highly-optimized, rule-based Logic Engine designed to act as a primary firewall and router for user input.

## 🚀 Architectural Blueprint: The IPO Model

This project is built strictly on the **Input-Process-Output (IPO) framework** to ensure 100% white-box traceability, a critical requirement for enterprise software.

1. **Input & Sanitization Pipeline**
   - Raw user input is intercepted and normalized to handle casing, whitespace, and formatting variances before hitting the logic gates.
2. **Process (The Logic Skeleton)**
   - Inputs are routed through deterministic rule-sets to extract intent.
   - **Algorithmic Efficiency:** To prevent the structural weakness and linear `O(n)` time complexity of nested `if-elif` ladders, this engine utilizes Hash Maps (Dictionaries). This provides an atomic `O(1)` direct-access lookup operation, regardless of the knowledge base size.
3. **Hybrid Architecture (Output & Fallback)**
   - If a deterministic rule matches, an **Instant Response** is delivered, ensuring maximum speed, zero hallucination risk, and strict compliance.
   - If no rule matches, the request is cleanly routed to a fallback function designed to interface with a probabilistic LLM core.

## 🛠️ Key Technical Features
* **Object-Oriented Design (OOP):** Encapsulated logic within the `LogicEngine` class for modular scalability.
* **Enterprise Logging:** Configured Python's native `logging` library for timestamped trace monitoring instead of standard print outputs.
* **Type Hinting:** Strict `typing` module implementation for safer integrations and better IDE linting.
* **Infinite Heartbeat Cycle:** A robust continuous `while` loop implementation with clean interrupt handling.

## 💻 Usage

To run the Logic Engine locally in your terminal:

```bash
python chatbot.py
```
