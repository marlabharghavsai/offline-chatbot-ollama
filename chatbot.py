import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# 20 adapted queries from Ubuntu Dialogue Corpus to E-commerce
QUERIES = [
    "How do I track the shipping status of my recent order?",
    "My discount code is not working at checkout.",
    "Can I return an item if it doesn't fit?",
    "Do you ship internationally?",
    "How long does a refund take to process?",
    "I received the wrong item in my package. What should I do?",
    "Where can I find the sizing guide for your shirts?",
    "How do I reset my account password?",
    "The website crashed while I was placing an order. Did it go through?",
    "Can I change the shipping address for an order I just placed?",
    "Do you offer any student discounts?",
    "How can I contact customer support by phone?",
    "My package is marked as delivered, but I haven't received it.",
    "Are there any special instructions for washing this sweater?",
    "What payment methods do you accept?",
    "Can I use multiple gift cards on a single purchase?",
    "How do I unsubscribe from the promotional emails?",
    "Is this backpack waterproof?",
    "Can I cancel my order before it ships?",
    "Do you sell replacement parts for this vacuum cleaner?"
]

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=120)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    # Ensure eval directory exists
    os.makedirs("eval", exist_ok=True)
    
    # Load templates
    with open("prompts/zero_shot_template.txt", "r", encoding="utf-8") as f:
        zero_shot_template = f.read()
        
    with open("prompts/one_shot_template.txt", "r", encoding="utf-8") as f:
        one_shot_template = f.read()

    results_file = "eval/results.md"
    
    with open(results_file, "w", encoding="utf-8") as f:
        # Write table header
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---|---|---|---|---|---|---|\n")
        
        for i, query in enumerate(QUERIES, 1):
            print(f"Processing Query {i}/{len(QUERIES)}: {query}")
            
            # Zero-shot
            prompt_zero = zero_shot_template.replace("{query}", query)
            resp_zero = query_ollama(prompt_zero)
            # Replace newlines in response so it fits in markdown table
            resp_zero_clean = resp_zero.replace("\n", " ")
            f.write(f"| {i} | \"{query}\" | Zero-Shot | {resp_zero_clean} |  |  |  |\n")
            
            # One-shot
            prompt_one = one_shot_template.replace("{query}", query)
            resp_one = query_ollama(prompt_one)
            resp_one_clean = resp_one.replace("\n", " ")
            f.write(f"| {i} | \"{query}\" | One-Shot | {resp_one_clean} |  |  |  |\n")
            
            # Flush to file so we can see progress
            f.flush()
            
    print(f"Done! Results written to {results_file}.")

if __name__ == "__main__":
    main()
