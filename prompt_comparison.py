import os
import json
from datetime import datetime
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-2.5-flash-lite"

# 5 prompting techniques
TECHNIQUES = {
    "zero_shot": "You are a helpful assistant. Answer the question clearly and concisely.",

    "few_shot": """You are a helpful assistant. Here are examples of how to answer:

Q: What is Python?
A: Python is a high-level programming language known for readability and versatility.

Q: What is Docker?
A: Docker is a platform for packaging applications into containers that run consistently across environments.

Answer the user's question in the same concise style.""",

    "chain_of_thought": """You are a helpful assistant. Think through the question step by step before answering.

First, break down what's being asked.
Then, work through the reasoning.
Finally, give your answer.

Show all your work.""",

    "expert_persona": """You are a senior AI engineer with 10 years of experience building production LLM systems at companies like Google and OpenAI. Answer from that perspective, using precise technical language and referencing real-world patterns.""",

    "structured": """You are a helpful assistant. Always structure your answer in this exact format:

DEFINITION: (1 sentence)
KEY POINTS:
- point 1
- point 2
- point 3
EXAMPLE: (1 concrete example)
USE CASE: (when you'd use this)"""
}


def run_technique(technique_name, system_prompt, question):
    """Call Gemini with a specific prompting technique."""
    full_prompt = f"{system_prompt}\n\nQuestion: {question}"

    response = client.models.generate_content(
        model=MODEL,
        contents=full_prompt
    )
    return response.text


def compare_all(question):
    """Run the question through all 5 techniques and return results."""
    results = {}
    for name, system in TECHNIQUES.items():
        print(f"Running {name}...")
        try:
            results[name] = run_technique(name, system, question)
        except Exception as e:
            results[name] = f"Error: {str(e)}"
    return results


def save_results(question, results):
    """Save comparison to a JSON file."""
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"results/comparison_{timestamp}.json"

    data = {
        "question": question,
        "model": MODEL,
        "timestamp": timestamp,
        "results": results
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\nSaved to {filename}")
    return filename


def print_results(question, results):
    """Pretty print results to the terminal."""
    print("\n" + "=" * 70)
    print(f"QUESTION: {question}")
    print("=" * 70)

    for name, response in results.items():
        print(f"\n--- {name.upper().replace('_', ' ')} ---")
        print(response)
        print()


if __name__ == "__main__":
    question = input("Ask a question: ").strip()
    if not question:
        question = "What is RAG and when should I use it?"

    results = compare_all(question)
    print_results(question, results)
    save_results(question, results)