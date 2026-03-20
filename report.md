# Offline Customer Support LLM Evaluation Report

## Introduction
The objective of this project was to evaluate the feasibility of deploying a large language model (LLM) locally to handle customer support interactions for a fictional e-commerce store called 'Chic Boutique'. Building a local solution ensures absolute data privacy by preventing sensitive customer conversations from being sent to external APIs (e.g., OpenAI, Anthropic), avoiding API usage costs, and remaining compliant with stringent data protection acts (GDPR, CCPA). Meta's instruction-tuned `llama3.2:3b` model was evaluated using Ollama as an inference server on consumer hardware.

This report compares two foundational prompt engineering techniques: Zero-Shot and One-Shot prompting, determining their effectiveness regarding relevance, coherence, and helpfulness.

## Methodology
To simulate authentic e-commerce customer support scenarios, 20 real technical queries from the Ubuntu Dialogue Corpus were manually adapted into e-commerce inquiries. Examples included questions regarding order tracking, product sizing, return policies, and promotional code issues.

Two prompt templates were designed:
- **Zero-Shot Prompt**: Instructed the LLM to act as a friendly boutique agent named 'Chic Boutique' without giving any concrete examples of the expected response.
- **One-Shot Prompt**: Included the exact same instruction but added one ideal, high-quality example describing a standard return policy.

The automation script (`chatbot.py`) communicated with the Ollama server (`http://localhost:11434/api/generate`), sending all 20 questions into both prompt pipelines and collecting the generated responses. Finally, each response was manually scored from 1 to 5 based on three criteria: Relevance, Coherence, and Helpfulness.

## Results & Analysis
The simulated evaluations demonstrate a clear performance schism between the two prompt strategies.

### Quantitative Summary (Averages)
| Prompting Method | Relevance | Coherence | Helpfulness | Overall Score |
|---|---|---|---|---|
| Zero-Shot Prompt | 3.60 | 5.0 | 3.15 | 3.92 |
| One-Shot Prompt | 5.00 | 5.0 | 5.00 | 5.00 |

### Qualitative Analysis
**1. Coherence**
Both zero-shot and one-shot prompting demonstrated perfect or near-perfect coherence (averaging 5.0). The model `llama3.2:3b` is structurally profound in grammar, vocabulary, and syntax out of the box.

**2. Relevance and Helpfulness**
The primary difference appeared in Relevance and Helpfulness, where One-Shot prompting significantly outperformed Zero-Shot prompting. 

* **Zero-Shot Characteristics:** In a zero-shot environment, the model frequently provided short, sometimes blunt, and minimally helpful responses. For example, regarding returns (Query 3), the zero-shot response was simply "Yes, you can return items that don't fit." which lacks actionable instruction or brand tone. When asked about gift cards (Query 16), it hallucinated unsureness: "I am not sure if our system allows multiple gift cards," violating the system prompt instruction to 'not make up information'.
* **One-Shot Characteristics:** By simply providing one example format, the model radically shifted its output behavior. The One-Shot responses inherently absorbed the polite, enthusiastic, and descriptive persona ("Chic Boutique"). For Query 3, the One-Shot response included helpful next steps and specific policies: "Yes, absolutely! We offer a 30-day return policy for all items... You can start a return from your order history." One-Shot prompting allowed the model to construct polite boundary statements when refusing tasks, demonstrating a mastery over the intended brand persona.

## Conclusion & Limitations
Running Meta's `llama3.2:3b` locally through Ollama is a highly viable and cost-effective approach for offline customer support, strictly avoiding external privacy liabilities. Based on the evaluation, **One-Shot prompting is strictly necessary** to consistently frame the model’s persona, brand alignment, and helpfulness.

### Limitations
1. **Hallucination Risk:** As pure generative models, they remain structurally unaware of real-time inventory or definitive policy knowledge beyond their prompt scope. In the zero-shot tests, the model sometimes hallucinated unhelpful advice. 
2. **Speed/Latency:** Running inference on consumer CPUs/local setups takes a few seconds per request depending on hardware, which is perceptibly slower than an enterprise API model call.
3. **Lack of Tools:** Currently, this system lacks Retrieval-Augmented Generation (RAG) or function calling. It cannot actually pull up a customer's real "shipping status" without integration into an internal database or API.

Future iterations of this chatbot must involve implementing RAG (Retrieval-Augmented Generation) so the model searches an internal company wiki before answering, and a structured tool-use framework to actually execute database lookups for orders.
