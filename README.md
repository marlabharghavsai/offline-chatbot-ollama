# Offline Customer Support Chatbot using Ollama & Llama 3.2

## Project Overview

This project demonstrates how to build a **fully offline customer support chatbot** for an e-commerce platform using **Ollama** and the **Llama 3.2 (3B)** language model.

The chatbot processes customer queries such as order tracking, return policies, and discount issues without sending any data to external servers. This ensures **data privacy, security, and zero API cost**, making it suitable for real-world enterprise use cases.

---

## Objectives

* Deploy and run a **local Large Language Model (LLM)** using Ollama
* Implement **zero-shot and one-shot prompt engineering techniques**
* Evaluate model performance using a structured scoring methodology
* Ensure **completely offline AI inference**

---

## Key Concepts

### Large Language Model (LLM)

A neural network trained on large text datasets that generates human-like responses based on probability.

### Ollama

A local LLM runtime that allows you to download and run models like Llama 3.2 on your machine.

### Prompt Engineering

Designing effective prompts to guide model responses:

* **Zero-shot** → No examples provided
* **One-shot** → One example included

---

## System Architecture

```
User Query → chatbot.py → Prompt Template → Ollama API
→ Llama 3.2 Model → Response → Results Logged
```

All processing happens **locally** via:

```
http://localhost:11434/api/generate
```

---

## Project Structure

```
your-project/
│
├── chatbot.py                # Main script
├── README.md                # Project documentation
├── setup.md                 # Setup instructions
├── report.md                # Final analysis
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
    └── results.md           # Evaluation results
```

---

## Technologies Used

* Python
* Ollama
* Llama 3.2 (3B)
* Requests Library
* Hugging Face Datasets

---

## Features

* Fully **offline chatbot**
* No external API dependency
* Handles **20+ customer queries**
* Compares **zero-shot vs one-shot prompting**
* Structured evaluation with scoring

---

## Workflow

1. Load customer queries
2. Apply prompt templates
3. Send request to Ollama API
4. Generate response using Llama 3.2
5. Store results in `eval/results.md`
6. Evaluate responses manually

---

## Evaluation Criteria

Each response is scored based on:

| Metric      | Description                   |
| ----------- | ----------------------------- |
| Relevance   | Accuracy of response to query |
| Coherence   | Grammar and clarity           |
| Helpfulness | Practical usefulness          |

Scores range from **1 (Poor) to 5 (Excellent)**.

---

## Prompting Techniques

### Zero-Shot

* No example provided
* Relies only on instructions

### One-Shot

* Includes one example
* Helps improve response consistency and tone

---

## Key Findings

* One-shot prompting generally produces:

  * More structured responses
  * Better tone and clarity
* Zero-shot responses are faster but sometimes less precise
* Local LLM works well for **basic customer support tasks**

---

## Limitations

* No real-time order data access
* May generate incorrect (hallucinated) responses
* Slower compared to cloud-based APIs
* Limited capability due to smaller (3B) model

---

## Future Improvements

* Integrate with database for real order tracking
* Use larger models (7B, 13B) for better accuracy
* Add conversation memory (multi-turn chat)
* Build a web UI for user interaction

---

## How to Run

```bash
# Pull model
ollama pull llama3.2:3b

# Run chatbot
python chatbot.py
```

---

## Use Cases

* E-commerce customer support
* Privacy-sensitive AI applications
* Offline AI assistants
* Enterprise internal tools

---
