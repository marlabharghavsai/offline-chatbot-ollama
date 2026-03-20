# Setup Instructions

These instructions explain how to set up the environment and run the customer support chatbot project using a local Ollama instance.

## 1. Prerequisites
- **Python 3.8+** installed on your system.
- **Ollama** installed on your system to run the models locally.

## 2. Install Ollama
Download and install Ollama from [the official website](https://ollama.com/download). Follow the installation instructions for Windows, macOS, or Linux.

Once installed, open a terminal and run the following command to download the desired Llama model:
```bash
ollama pull llama3.2:3b
```
*(Note: The download size is approximately 2GB, so this may take a few minutes.)*

## 3. Set Up the Python Environment
It is highly recommended to use a virtual environment for this project to keep dependencies organized.
Open your terminal in the project directory and run:

```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Install required packages
pip install requests datasets
```

## 4. Running the Chatbot
Ensure that Ollama is currently running in the background. Then, execute the script:
```bash
python chatbot.py
```

The script will iterate over 20 adapted e-commerce queries, generating responses for each query using both zero-shot and one-shot prompting methods.

## 5. View Evaluation Results
When the script completes, check the generated results table under:
`eval/results.md`
