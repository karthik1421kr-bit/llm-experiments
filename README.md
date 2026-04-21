# LLM Experiments

A prompt engineering playground that compares 5 different prompting techniques on the same question using Google's Gemini API.

## What This Shows

The same question can produce very different LLM responses depending on how you prompt it. This tool runs one question through 5 techniques in parallel and saves the outputs for comparison.

## Techniques Implemented

1. **Zero-Shot** — No examples, just instructions. The baseline.
2. **Few-Shot** — 2-3 examples in the system prompt teach the model the pattern.
3. **Chain-of-Thought** — Forces step-by-step reasoning. Improves logic and math.
4. **Expert Persona** — Roleplay as a senior engineer. Adds technical depth.
5. **Structured Output** — Enforces a specific format. Useful for data pipelines.

## Tech Stack

- Python 3.12+
- Google GenAI SDK (`google-genai`)
- Gemini 2.5 Flash-Lite
- python-dotenv for secrets management

## Setup

```bash
# Clone and enter the repo
git clone https://github.com/YOUR_USERNAME/llm-experiments.git
cd llm-experiments

# Install dependencies
pip install -r requirements.txt

# Add your Gemini API key
echo GEMINI_API_KEY=your_key_here > .env

# Run the comparison
python prompt_comparison.py
```

## Example Output

**Question:** "What is RAG?"

- **Zero-Shot** This will give a direct answer .
- **Few Shot**  This will give answer and further explanation related to the question
- **Chain-of-Thought** This will give a detailed breakdown of how a llm gives the answer
- **Expert Persona** This will roleplay as a person in the field related to the question and gives an expert answer
- **Structured** This will give a structured answer which includes(definition, keypoints, remarks)
See the `results/` folder for full comparisons across multiple test questions.

## Key Findings

After running 10+ comparisons:

- **Chain-of-Thought** is essential for math/logic questions — Zero-Shot often guesses wrong
- **Few-Shot** gives the most consistent output format across runs
- **Expert Persona** produces the highest-quality technical responses but can be verbose
- **Structured** is the most production-friendly — responses are parseable

## Next Steps

- [ ] Add LLM-as-judge evaluation (score each response on accuracy/clarity)
- [ ] Add cost tracking per technique
- [ ] Support for OpenAI and Anthropic APIs for cross-provider comparison